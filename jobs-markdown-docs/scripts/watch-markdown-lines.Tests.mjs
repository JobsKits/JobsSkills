// Created by Jobs on 2026年12月20日，星期日.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawn, execFileSync } from 'node:child_process';
import { once } from 'node:events';
import { setTimeout as pause } from 'node:timers/promises';
import { test } from 'node:test';
import { withLineCount } from '../assets/markdown-toc/MarkdownToc.mjs';

const script = fileURLToPath(new URL('./watch-markdown-lines.mjs', import.meta.url));
const source = ['# 测试', '', '[toc]', '', '## 🔥 <span id="前言">前言</span>', '',
  '> 当前总行数：999（有效行，不计空行、以 # 开头的行和代码围栏行，代码正文计入）', '', '正文', ''].join('\r\n');

test('仅刷新审核清单内保存的文档，保留冲突、链接、锁和最新正文', { timeout: 30000 }, async t => {
  const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'jobs-watch-')));
  const repo = path.join(root, '仓库');
  const dir = path.join(repo, '中文 空格');
  fs.mkdirSync(dir, { recursive: true });
  const git = (args, input) => execFileSync('git', args, { cwd: repo, encoding: 'utf8', input });
  git(['init', '-q']);
  const [doc, empty, conflict, plain, link, foreign] = ['文档', '缺标记', '冲突', '未批准', '链接', '其它'].map(n => path.join(dir, n+'.md'));
  for (const file of [doc, empty, conflict, plain, foreign]) fs.writeFileSync(file, source);
  if (process.platform !== 'win32') fs.symlinkSync(foreign, link);
  const inventory = path.join(root, '审核.json');
  fs.writeFileSync(inventory, JSON.stringify({ root, candidates: [doc, empty, conflict, plain, link]
    .map(file => ({ path: file, repoRoot: repo, approved: file !== plain })) }));
  const child = spawn(process.execPath, [script, '--inventory', inventory]);
  t.after(async () => {
    if (child.exitCode === null && !child.signalCode) {
      const done = once(child, 'exit');
      child.kill('SIGTERM');
      await done;
    }
    fs.rmSync(root, { recursive: true, force: true });
  });
  let output = '';
  let errors = '';
  child.stdout.on('data', data => { output += data; });
  child.stderr.on('data', data => { errors += data; });
  const read = file => fs.readFileSync(file,'utf8');
  const until = async predicate => {
    for (let i = 0; i < 100 && !predicate(); i++) await pause(50);
    assert.ok(predicate(), output + errors);
  };
  await until(() => output.includes('正在监听'));
  assert.equal(read(doc), source);
  fs.writeFileSync(doc, source+'first');
  fs.writeFileSync(doc+'.tmp', source+'second');
  fs.renameSync(doc+'.tmp', doc);
  fs.writeFileSync(empty, '# 没有标记');
  fs.writeFileSync(conflict, source+'<<<<<<< ours\n=======\n>>>>>>> theirs');
  fs.writeFileSync(plain, source+'unapproved');
  if (process.platform !== 'win32') {
    fs.unlinkSync(link);
    fs.symlinkSync(foreign, link);
  }
  await until(() => read(doc) === withLineCount(source+'second'));
  await pause(750);
  assert.equal(read(empty), '# 没有标记');
  assert.ok(read(conflict).includes('999'));
  assert.equal(read(plain), source+'unapproved');
  assert.equal(read(foreign), source);
  assert.equal((output.match(/已更新/g) ?? []).length, 1);
  const lock = path.join(repo, '.git', 'index.lock');
  fs.writeFileSync(lock, '');
  fs.writeFileSync(doc, source+'locked');
  await until(() => errors.includes('Git 操作进行中'));
  assert.equal(read(doc), source+'locked');
  fs.unlinkSync(lock);
  const blob = git(['hash-object', '-w', '--stdin'], source).trim();
  git(['update-index', '--index-info'], `100644 ${blob} 2\t中文 空格/冲突.md\n`);
  const staged = git(['ls-files', '--stage']);
  fs.writeFileSync(conflict, source+'手工解冲突');
  await until(() => errors.includes('暂存区存在冲突'));
  assert.equal(read(conflict), source+'手工解冲突');
  fs.unlinkSync(doc);
  await pause(650);
  assert.ok(!fs.existsSync(doc));
  fs.writeFileSync(doc, source+'third');
  await until(() => read(doc) === withLineCount(source+'third'));
  assert.equal(git(['ls-files', '--stage']), staged);
  assert.ok(!fs.readdirSync(dir).some(name => name.endsWith('.tmp')));
});
