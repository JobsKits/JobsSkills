// Created by Jobs on 2026年12月20日，星期日.
// 只处理前台监听期间保存的已审核文件，不触碰 Git 索引。
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { randomUUID } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { withLineCount } from '../assets/markdown-toc/MarkdownToc.mjs';

const decode = bytes => new TextDecoder('utf-8', { fatal: true, ignoreBOM: true }).decode(bytes);
const key = file => process.platform === 'darwin' ? file.normalize('NFC') : file;
const busy = ['index.lock', 'HEAD.lock', 'MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD',
  'rebase-merge', 'rebase-apply', 'sequencer'];

function relativeTo(root, file) {
  const name = path.relative(root, file);
  if (!path.isAbsolute(file) || path.isAbsolute(name) || name.split(path.sep).includes('..')) {
    throw new Error(`路径越界或非绝对路径 ${file}`);
  }
  return name;
}

function approvedFiles(inventory) {
  const { root, candidates } = JSON.parse(decode(fs.readFileSync(inventory)));
  if (!path.isAbsolute(root) || fs.lstatSync(root).isSymbolicLink()) throw new Error('需要真实的绝对根目录');
  const scope = fs.realpathSync(root);
  const files = new Map();
  for (const item of candidates) {
    if (item.approved !== true) continue;
    const repo = path.join(scope, relativeTo(root, item.repoRoot));
    const file = path.join(repo, relativeTo(item.repoRoot, item.path));
    if (!/\.md$/i.test(file) || /[\r\n]/.test(file) || files.has(key(file)) ||
        relativeTo(scope, file).split(path.sep).some(part => /^(\.git|node_modules|Pods|\.dart_tool|build|DerivedData)$/i.test(part))) {
      throw new Error(`清单路径非法、重复或属于排除目录 ${file}`);
    }
    files.set(key(file), { scope, repo, file });
  }
  if (!files.size) throw new Error('清单没有已审核文档');
  return { scope, files };
}

function snapshot({ scope, file }) {
  let current = scope;
  if (!fs.lstatSync(scope).isDirectory()) throw new Error('授权根目录已变更');
  for (const part of relativeTo(scope, file).split(path.sep)) {
    current = path.join(current, part);
    if (fs.lstatSync(current).isSymbolicLink()) throw new Error('拒绝符号链接');
  }
  const stat = fs.lstatSync(file, { bigint: true });
  if (!stat.isFile() || stat.nlink !== 1n || !(stat.mode & 0o222n)) throw new Error('需要可写的独立普通文件');
  return [stat.dev, stat.ino, stat.size, stat.mtimeNs, stat.ctimeNs, stat.mode].join('/');
}

function gitDirectory({ repo, file }) {
  const git = args => execFileSync('git', ['--no-optional-locks', '--literal-pathspecs', ...args], {
    cwd: path.dirname(file), stdio: ['ignore', 'pipe', 'pipe'], encoding: 'utf8', timeout: 5000
  });
  const [root, dir] = git(['rev-parse', '--show-toplevel', '--absolute-git-dir']).trimEnd().split(/\r?\n/);
  if (key(fs.realpathSync(root)) !== key(repo)) throw new Error('实际 Git 根与审核清单不符');
  if (git(['ls-files', '--unmerged', '-z', '--', path.basename(file)])) throw new Error('暂存区存在冲突');
  return dir;
}

function refresh(entry) {
  const { file } = entry;
  const version = snapshot(entry);
  const before = decode(fs.readFileSync(file));
  const field = /^> 当前总行数：\d+/m;
  if (!field.test(before)) return;
  if (/^(?:<{7,}|>{7,})(?:[ \t]|$)/m.test(before)) throw new Error('文档含冲突标记');
  const after = withLineCount(before);
  if (after === before) return;
  if (!field.test(after) || before.replace(field, '') !== after.replace(field, '') || withLineCount(after) !== after) {
    throw new Error('转换超出统计字段或重复转换结果不一致');
  }
  const dir = gitDirectory(entry);
  const check = () => {
    if (busy.some(name => fs.existsSync(path.join(dir, name)))) throw new Error('Git 操作进行中');
    if (snapshot(entry) !== version || decode(fs.readFileSync(file)) !== before) throw new Error('文档已变化，保留新版本');
  };
  check();
  const tmp = path.join(path.dirname(file), `.jobs-lines-${randomUUID()}.tmp`);
  const fd = fs.openSync(tmp, 'wx', 0o600);
  try {
    try {
      fs.writeFileSync(fd, after);
      fs.fchmodSync(fd, fs.statSync(file).mode & 0o777);
    } finally { fs.closeSync(fd); }
    check();
    fs.renameSync(tmp, file);
  } catch (error) {
    fs.rmSync(tmp, { force: true });
    throw error;
  }
  console.log(`已更新 ${file}`);
}

function watch(inventory) {
  const { scope, files } = approvedFiles(inventory);
  const pending = new Map();
  const watchers = [];
  function stop() {
    for (const watcher of watchers) watcher.close();
    for (const timer of pending.values()) clearTimeout(timer);
  }
  // 监听目录而非文件，兼容编辑器以改名替换原文件的保存方式。
  const recursive = ['darwin', 'win32'].includes(process.platform);
  const roots = recursive ? [scope] : new Set([...files.values()].map(({ file }) => path.dirname(file)));
  try {
    for (const root of roots) {
      if (!recursive && fs.realpathSync(root) !== root) throw new Error(`拒绝链接目录 ${root}`);
      const watcher = fs.watch(root, { recursive }, (_, name) => {
        if (!name || !/\.md$/i.test(name)) return;
        const entry = files.get(key(path.resolve(root, name)));
        if (!entry) return;
        clearTimeout(pending.get(entry));
        pending.set(entry, setTimeout(() => {
          pending.delete(entry);
          try { refresh(entry); }
          catch (error) { if (error.code !== 'ENOENT') console.error(`跳过 ${entry.file}，${error.message}`); }
        }, 450));
      });
      watchers.push(watcher);
      watcher.on('error', error => { stop(); console.error(error.message); process.exitCode = 1; });
    }
  } catch (error) { stop(); throw error; }
  process.once('SIGINT', stop);
  process.once('SIGTERM', stop);
  console.log(`正在监听 ${files.size} 份已审核文档的保存操作，Ctrl+C 停止。`);
}

try {
  if (process.argv.length !== 2 && (process.argv.length !== 4 || process.argv[2] !== '--inventory')) {
    throw new Error('用法 node watch-markdown-lines.mjs [--inventory 已审核清单.json]');
  }
  if (['GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR', 'GIT_INDEX_FILE'].some(name => process.env[name])) {
    throw new Error('请在未覆盖 Git 路径的普通终端运行');
  }
  watch(process.argv[3] ?? path.join(os.homedir(), '.local/share/jobs-markdown-toc/line-counts.json'));
} catch (error) { console.error(error.message); process.exitCode = 1; }
