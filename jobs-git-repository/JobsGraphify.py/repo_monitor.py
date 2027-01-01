"""macOS 用户级新仓监听。只建本地图谱目录并补充忽略规则，不运行图谱分析。"""

import argparse
import ctypes as c
import fcntl
import logging
import os
import plistlib
import stat
import subprocess
import sys
import time
from logging.handlers import RotatingFileHandler
from pathlib import Path

HOME = Path.home().resolve()
ROOT = HOME / "Documents/GitHub"
LABEL = "com.jobs.graphify-repos"
PLIST = HOME / "Library/LaunchAgents" / f"{LABEL}.plist"
DATA = HOME / "Library/Application Support/Jobs/GraphifyRepos"
LOG = HOME / "Library/Logs" / f"{LABEL}.log"
COMMAND = Path(__file__).resolve().with_name("JobsGraphify.py")
DOMAIN = f"gui/{os.getuid()}"
SERVICE = f"{DOMAIN}/{LABEL}"
OUTPUTS = (".graphify-out", "graphify-out")
SKIP = {".git", *OUTPUTS, "Pods", "node_modules", ".dart_tool", "build", "DerivedData"}
LOGGING = logging.getLogger(LABEL)


# 按仓库相对于 GitHub 的第一层判断，允许业务仓库内的 IM 和 3rd。
def in_scope(repo):
    if not repo.is_relative_to(ROOT):
        return False
    parts = repo.relative_to(ROOT).parts
    return bool(parts) and parts[0].casefold() not in {"3rd", "im"} and not SKIP.intersection(parts)


def git(repo, *args, data=None):
    return subprocess.run(
        ["/usr/bin/git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", repo, *args],
        input=data, capture_output=True, timeout=10,
        env={"HOME": str(HOME), "PATH": "/usr/bin:/bin", "GIT_NO_LAZY_FETCH": "1",
             "GIT_TERMINAL_PROMPT": "0"},
    )


# 检查实际生效的规则，避免被后面的 ! 例外抵消。全局忽略不能代替仓库规则。
def active_rules(repo):
    probes = b"".join(os.fsencode(name + "/graph.json") + b"\0" for name in OUTPUTS)
    result = git(repo, "check-ignore", "--no-index", "-v", "-z", "--stdin", data=probes)
    if result.returncode not in (0, 1):
        raise OSError("无法核对 Git 忽略规则")
    lines = result.stdout.split(b"\0")[:-1]
    return {
        path.split(b"/")[0] for source, _, rule, path in zip(*[iter(lines)] * 4)
        if source == b".gitignore" and not rule.startswith(b"!")
    }


def append_rules(repo, directory):
    flags = os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(".gitignore", flags, 0o644, dir_fd=directory), "a+b", buffering=0) as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        info = os.fstat(handle.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.getuid():
            raise OSError("跳过非普通文件、硬链接或其他用户的 .gitignore")
        handle.seek(0)
        raw = handle.read()
        if b"\0" in raw:
            raise OSError("跳过含 NUL 的 .gitignore")
        rules = {line.strip().lstrip(b"/") for line in raw.removeprefix(b"\xef\xbb\xbf").splitlines()}
        active = active_rules(repo)
        missing = [name + b"/" for name in map(os.fsencode, OUTPUTS)
                   if name + b"/" not in rules or name not in active]
        if not missing:
            return False
        newline = b"\r\n" if b"\r\n" in raw else b"\n"
        comment = "# 本仓库及子目录的 Graphify 图谱、报告和缓存只保留在本机。".encode()
        block = newline.join([comment, *missing])
        if raw:
            block = (newline if raw.endswith(newline) else newline * 2) + block
        if not raw or raw.endswith(newline):
            block += newline
        current = os.stat(".gitignore", dir_fd=directory, follow_symlinks=False)
        if not os.path.samestat(info, current) or current.st_mtime_ns != info.st_mtime_ns:
            raise OSError(".gitignore 正在被其他程序修改")
        if handle.write(block) != len(block):
            raise OSError(".gitignore 写入不完整")
        if active_rules(repo) != set(map(os.fsencode, OUTPUTS)):
            raise OSError("Git 未采用预期的忽略规则")
        return True


def ensure(repo):
    if not in_scope(repo) or repo.resolve(strict=True) != repo or ROOT.is_symlink():
        raise ValueError("路径超出范围，或含软链接")
    marker = repo / ".git"
    if marker.is_symlink() or not (marker.is_dir() or marker.is_file()):
        raise ValueError("本层没有有效的 .git")
    result = git(repo, "rev-parse", "--show-toplevel", "--absolute-git-dir")
    if result.returncode:
        raise ValueError("工作树尚未就绪")
    top, gitdir = map(Path, os.fsdecode(result.stdout).splitlines())
    if not top.samefile(repo):
        raise ValueError("工作树根目录不匹配")
    # git clone 可能先创建临时 HEAD，稍后才检出项目的 .gitignore。
    if any((gitdir / lock).exists() for lock in ("index.lock", "HEAD.lock", "config.lock")):
        raise BlockingIOError("Git 正在写入")
    if (gitdir / "HEAD").read_bytes().strip() == b"ref: refs/heads/.invalid":
        raise BlockingIOError("正在克隆")
    folder = repo / OUTPUTS[0]
    if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
        raise OSError("图谱路径不是普通目录")
    directory = os.open(repo, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        changed = append_rules(repo, directory)
        if not folder.exists():
            os.mkdir(OUTPUTS[0], 0o755, dir_fd=directory)
            changed = True
        return changed
    finally:
        os.close(directory)



# FSEvents 只传送变动路径。用系统框架，避免给 Graphify 的虚拟环境添加依赖。
def watch():
    cf = c.CDLL("/System/Library/Frameworks/CoreFoundation.framework/CoreFoundation")
    fs = c.CDLL("/System/Library/Frameworks/CoreServices.framework/CoreServices")
    ptr, u32, u64 = c.c_void_p, c.c_uint32, c.c_uint64
    callback = c.CFUNCTYPE(None, ptr, ptr, c.c_size_t, c.POINTER(c.c_char_p),
                           c.POINTER(u32), c.POINTER(u64))

    def bind(fn, result, *args):
        fn.restype, fn.argtypes = result, args
        return fn

    create = bind(fs.FSEventStreamCreate, ptr, ptr, callback, ptr, ptr, u64, c.c_double, u32)
    schedule = bind(fs.FSEventStreamScheduleWithRunLoop, None, ptr, ptr, ptr)
    run = bind(cf.CFRunLoopRunInMode, c.c_int, ptr, c.c_double, c.c_bool)
    stop = bind(cf.CFRunLoopStop, None, ptr)
    loop = bind(cf.CFRunLoopGetCurrent, ptr)()
    mode = ptr.in_dll(cf, "kCFRunLoopDefaultMode")
    string = bind(cf.CFStringCreateWithFileSystemRepresentation, ptr, ptr, c.c_char_p)(
        None, os.fsencode(ROOT))
    paths = bind(cf.CFArrayCreate, ptr, ptr, ptr, c.c_long, ptr)(None, c.byref(ptr(string)), 1, None)
    current_id = bind(fs.FSEventsGetCurrentEventId, u64)()
    checkpoint = DATA / "event-id"

    def save(event_id):
        temp = DATA / "event-id.new"
        temp.write_text(f"{started} {event_id}\n")
        temp.replace(checkpoint)

    if checkpoint.exists():
        birth, cursor = checkpoint.read_text().split()
        started, since = float(birth), min(int(cursor), current_id)
    else:
        started, since = time.time(), current_id
        save(since)
    latest = since
    pending = {}
    dropped = False
    must_scan, history_done, root_changed = 0x01, 0x10, 0x20
    created, renamed, is_dir = 0x100, 0x800, 0x20000

    def queue(repo):
        if in_scope(repo):
            pending[repo] = (time.monotonic() + 0.35, 0)

    @callback
    def receive(_stream, _context, count, names, flags, ids):
        nonlocal latest, dropped
        try:
            for i in range(count):
                flag = flags[i]
                if flag & history_done:
                    continue
                latest = max(latest, ids[i])
                if flag & (must_scan | root_changed):
                    dropped = True
                if not flag & (created | renamed):
                    continue
                name = names[i]
                if name.endswith(b"/.git"):
                    queue(Path(os.fsdecode(name)).parent)
                elif name.endswith(b"/.git/HEAD"):
                    queue(Path(os.fsdecode(name)).parent.parent)
                elif flag & renamed and flag & is_dir:
                    folder = Path(os.fsdecode(name))
                    if in_scope(folder) and (folder / ".git").exists():
                        queue(folder)
        except Exception:
            LOGGING.exception("接收目录事件失败")
            dropped = True
        if pending or dropped:
            stop(loop)

    # WatchRoot、IgnoreSelf、FileEvents。监听中断时从本地事件序号续接。
    stream = create(None, receive, None, paths, since, 0.15, 0x04 | 0x08 | 0x10)
    if not stream:
        raise RuntimeError("无法创建 FSEvents 监听")
    schedule(stream, loop, mode)
    if not bind(fs.FSEventStreamStart, c.c_bool, ptr)(stream):
        raise RuntimeError("无法开始 FSEvents 监听")
    READY.write_text(str(os.getpid()))
    LOGGING.info("已开始监听 %s", ROOT)
    while True:
        deadline = min((when for when, _ in pending.values()), default=time.monotonic() + 1800)
        run(mode, max(0.01, deadline - time.monotonic()), False)
        if not ROOT.is_dir() or ROOT.is_symlink():
            raise RuntimeError("GitHub 目录不可用")
        if dropped:
            # 仅当系统报告丢失事件时补扫，已有仓库按 .git 创建时间跳过。
            dropped = False
            for folder, dirs, files in os.walk(ROOT):
                root = Path(folder)
                if ".git" in dirs or ".git" in files:
                    queue(root)
                dirs[:] = [d for d in dirs if in_scope(root / d) and not (root / d).is_symlink()]
        for repo, (due, attempts) in list(pending.items()):
            if due > time.monotonic():
                continue
            del pending[repo]
            marker = repo / ".git"
            try:
                if not marker.exists() or marker.lstat().st_birthtime < started:
                    continue
                if ensure(repo):
                    LOGGING.info("已补齐 %s", repo.relative_to(ROOT))
            except (OSError, ValueError, subprocess.SubprocessError) as exc:
                if attempts < 6 and marker.exists():
                    pending[repo] = (time.monotonic() + 2 ** attempts, attempts + 1)
                else:
                    LOGGING.warning("跳过 %s，%s", repo.relative_to(ROOT), exc)
        if not pending and latest > since:
            save(latest)
            since = latest



def launch(*args, check=True):
    return subprocess.run(["/bin/launchctl", *args], capture_output=True, text=True, check=check)


APP = DATA / "JobsGraphifyRepos.app"
HOST = Path("Contents/MacOS/JobsGraphifyRepos")
SOURCES = (COMMAND, Path(__file__).resolve())
READY = DATA / "ready"


def build_host():
    import tempfile
    import shutil

    DATA.mkdir(parents=True, exist_ok=True, mode=0o700)
    if APP.is_symlink():
        raise SystemExit(f"跳过应用软链接 {APP}")
    if APP.exists():
        info = plistlib.loads((APP / "Contents/Info.plist").read_bytes())
        if info.get("CFBundleIdentifier") != LABEL:
            raise SystemExit(f"请核对已有同名工具 {APP}")
        subprocess.run(["/usr/bin/codesign", "--verify", "--strict", APP], check=True)
        if all((APP / "Contents/Resources" / f.name).read_bytes() == f.read_bytes()
               for f in (*SOURCES, COMMAND.with_name("repo_host.c"))):
            return APP
    with tempfile.TemporaryDirectory(dir=DATA) as tmp:
        bundle = Path(tmp) / APP.name
        resources = bundle / "Contents/Resources"
        resources.mkdir(parents=True)
        (bundle / HOST).parent.mkdir()
        for source in (*SOURCES, COMMAND.with_name("repo_host.c")):
            shutil.copyfile(source, resources / source.name)
        info = {
            "CFBundleName": "JobsGraphifyRepos",
            "CFBundleIdentifier": LABEL,
            "CFBundleExecutable": HOST.name,
            "CFBundlePackageType": "APPL",
            "CFBundleVersion": "1",
            "LSUIElement": True,
            "NSDocumentsFolderUsageDescription":
                "在文稿的 GitHub 目录识别新 Git 仓库，只创建 .graphify-out 并补充 .gitignore。",
        }
        (bundle / "Contents/Info.plist").write_bytes(plistlib.dumps(info))
        subprocess.run(["/usr/bin/clang", "-O2", "-Wall", "-Wextra", "-framework", "CoreFoundation",
                        resources / "repo_host.c", "-o", bundle / HOST], check=True)
        subprocess.run(["/usr/bin/codesign", "--sign", "-", bundle], check=True)
        subprocess.run(["/usr/bin/codesign", "--verify", "--strict", bundle], check=True)
        backup = Path(tmp) / "previous.app"
        if APP.exists():
            APP.rename(backup)
        try:
            bundle.rename(APP)
        except OSError:
            if backup.exists():
                backup.rename(APP)
            raise
    return APP


def configure(action):
    task = {
        "Label": LABEL, "ProgramArguments": [str(APP / HOST)], "RunAtLoad": True,
        "KeepAlive": {"SuccessfulExit": False}, "ThrottleInterval": 30,
        "Umask": 0o022,
    }
    status = launch("print", SERVICE, check=False)
    if action == "status":
        print(f"{LABEL}  {PLIST}")
        if status.returncode:
            print("未加载")
            return 1
        state = next((line.strip() for line in status.stdout.splitlines()
                      if line.startswith("\tstate =")), "状态未知")
        print(f"{state}\n日志 {LOG}")
        return int(state != "state = running" or not READY.exists())
    if action == "install" and (not ROOT.is_dir() or ROOT.is_symlink()):
        raise SystemExit(f"需要本机 GitHub 工作目录 {ROOT}")
    if PLIST.is_symlink() or (PLIST.exists() and plistlib.loads(PLIST.read_bytes()) != task):
        raise SystemExit(f"已有同名配置，保留原文件 {PLIST}")
    if status.returncode == 0:
        if not PLIST.exists() or str(APP / HOST) not in status.stdout:
            raise SystemExit("已有同名任务，保留原服务")
        launch("bootout", SERVICE)
    READY.unlink(missing_ok=True)
    if action == "uninstall":
        PLIST.unlink(missing_ok=True)
        print("已停用新仓监听，保留各仓库文件、本机工具和本地日志。")
        return
    build_host()
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    if not PLIST.exists():
        with PLIST.open("xb") as handle:
            plistlib.dump(task, handle)
    launch("bootstrap", DOMAIN, str(PLIST))
    for _ in range(50):
        if READY.exists():
            print(f"已启动新仓监听 {PLIST}")
            return
        time.sleep(0.1)
    raise SystemExit(f"已注册但尚未就绪，请检查文稿文件夹授权和日志 {LOG}")



def main(args):
    parser = argparse.ArgumentParser(prog="graphify --jobs-repos",
                                     description="macOS 新 Git 工作树的 Graphify 忽略规则")
    parser.add_argument("action", choices=("install", "status", "uninstall", "ensure", "watch"))
    parser.add_argument("path", nargs="?", type=Path)
    opts = parser.parse_args(args)
    if (opts.action == "ensure") != (opts.path is not None):
        parser.error("仅 ensure 需要指定仓库根目录")
    if opts.action == "ensure":
        try:
            print("已补齐" if ensure(opts.path.absolute()) else "目录和忽略规则已就绪")
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            raise SystemExit(f"未改动或未完成，请核对仓库。{exc}") from None
        return
    if opts.action != "watch":
        return configure(opts.action)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    handler = RotatingFileHandler(LOG, maxBytes=512 * 1024, backupCount=1, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    LOGGING.addHandler(handler)
    LOGGING.setLevel(logging.INFO)
    try:
        DATA.mkdir(parents=True, exist_ok=True, mode=0o700)
        with os.scandir(ROOT) as entries:
            next(entries, None)
        with (DATA / "watch.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            watch()
    except PermissionError as exc:
        LOGGING.error("需要允许 JobsGraphifyRepos 访问文稿文件夹。%s", exc)
        return 0
    except Exception:
        LOGGING.exception("新仓监听异常退出")
        raise

