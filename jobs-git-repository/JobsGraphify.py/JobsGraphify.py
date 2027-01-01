#!/usr/bin/env python3
"""Jobs 的 Graphify 入口。默认使用 .graphify-out，保留上游 CLI 和用户指定的文件参数。"""

import os
import sys
from functools import partial
from importlib import metadata
from pathlib import Path

HIDDEN = ".graphify-out"
LEGACY = "graphify-out"
VERSION = "0.8.20"
ENTRY = Path.home() / ".local/bin/graphify"
SOURCE = Path(__file__).resolve()
COMMANDS = {
    "update", "watch", "check-update", "cluster-only", "extract", "cache-check",
    "query", "path", "explain", "affected", "save-result", "tree", "benchmark",
    "merge-graphs", "diagnose", "export", "add",
}


# 优先使用 uv 的独立工具环境，无需给系统 Python 安装依赖。
def tool_bin():
    if os.name == "nt":
        data = Path(os.environ.get("APPDATA", Path.home() / "AppData/Roaming"))
        directory = "Scripts"
    else:
        data = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local/share"))
        directory = "bin"
    tools = Path(os.environ.get("UV_TOOL_DIR", data / "uv/tools"))
    return tools / "graphifyy" / directory


# 只切换已核实的用户级 uv 命令链接。恢复时不删除图谱或工具包。
def switch_entry(install):
    if os.name == "nt":
        raise SystemExit("Windows 请用 py JobsGraphify.py 直接调用，保留 graphify.exe。")
    upstream = tool_bin() / "graphify"
    if not ENTRY.is_symlink() or not upstream.is_file():
        raise SystemExit("未找到预期的 uv 入口软链接，已保留现有配置。")
    current = ENTRY.resolve(strict=True)
    expected, target = (upstream.resolve(), SOURCE) if install else (SOURCE, upstream.resolve())
    if current == target:
        print(f"{ENTRY} → {target}")
        return
    if current != expected or not os.access(target, os.X_OK):
        raise SystemExit("入口归属或执行权限不符，未更改。")
    candidate = ENTRY.with_name(f".jobs-graphify-{os.getpid()}")
    candidate.symlink_to(os.path.relpath(target, ENTRY.parent.resolve()) if install else target)
    try:
        if candidate.resolve(strict=True) != target:
            raise SystemExit("新入口未指向预期文件，已保留原命令。")
        if not ENTRY.is_symlink() or ENTRY.resolve() != current:
            raise SystemExit("入口已被其他进程更新，停止切换。")
        os.replace(candidate, ENTRY)
    finally:
        candidate.unlink(missing_ok=True)
    print(f"{ENTRY} → {target}")


# 只给 Windows 上的图谱根目录增加 Hidden 位，保留其他属性。
def hide_directory(directory):
    if directory.is_symlink() or not directory.is_dir():
        raise SystemExit(f"需要普通目录：{directory}")
    if os.name != "nt":
        return
    import ctypes
    import stat
    from ctypes import wintypes

    flags = directory.lstat().st_file_attributes
    if flags & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise SystemExit(f"跳过重解析点：{directory}")
    if flags & stat.FILE_ATTRIBUTE_HIDDEN:
        return
    set_attributes = ctypes.WinDLL("kernel32", use_last_error=True).SetFileAttributesW
    set_attributes.argtypes = (wintypes.LPCWSTR, wintypes.DWORD)
    set_attributes.restype = wintypes.BOOL
    if not set_attributes(str(directory), flags | stat.FILE_ATTRIBUTE_HIDDEN):
        raise ctypes.WinError(ctypes.get_last_error())
    if not directory.stat().st_file_attributes & stat.FILE_ATTRIBUTE_HIDDEN:
        raise SystemExit(f"未能设置隐藏属性：{directory}")


# Graphify 0.8.20 的部分子命令仍用 root / "graphify-out" 拼接路径。
class GraphPath(type(Path())):
    # 仅处理模块内部按单个目录名拼接的默认值。
    def __truediv__(self, part):
        return super().__truediv__(HIDDEN if part == LEGACY else part)

    # watch 可能长期运行，在目录创建后就处理 Windows 属性。
    def mkdir(self, *args, **kwargs):
        super().mkdir(*args, **kwargs)
        if os.name == "nt" and self.name == HIDDEN:
            hide_directory(self)


# 按上游位置参数和选项识别目标，避免把清单写进调用者目录。
def roots(command, args):
    target = Path.cwd()
    if command in {"update", "watch", "check-update", "cluster-only", "extract"}:
        options = iter(args)
        for value in options:
            if command == "cluster-only" and value in {"--graph", "--resolution", "--exclude-hubs"}:
                next(options, None)
            elif not value.startswith("-"):
                target = Path(value).resolve()
                break
    output = target
    option = {"cache-check": "--root", "extract": "--out"}.get(command)
    if option and option in args[:-1]:
        output = Path(args[args.index(option) + 1]).resolve()
    return target, output


# 未指定文件时补齐少数仍写死旧路径的命令行默认值。
def defaults(command, args):
    if command == "update" and all(arg.startswith("-") for arg in args):
        # 图谱可以跨机器移动，不能默认回到旧机 .graphify_root 记录的绝对目录。
        args.append(".")
    if command == "affected" and not any(arg == "--graph" or arg.startswith("--graph=") for arg in args):
        if args:
            args.extend(["--graph", f"{HIDDEN}/graph.json"])
    if command == "save-result" and not any(arg == "--memory-dir" or arg.startswith("--memory-dir=") for arg in args):
        args.extend(["--memory-dir", f"{HIDDEN}/memory"])
    if command == "benchmark" and not args:
        args.append(f"{HIDDEN}/graph.json")


# 适配仅在本次 CLI 进程内生效，不改系统 pathlib 和上游安装文件。
def run_hidden(command, args, target, output):
    os.environ["GRAPHIFY_OUT"] = HIDDEN
    from graphify import __main__ as cli
    from graphify import detect

    for root in {target, output}:
        folder = root / HIDDEN
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            raise SystemExit(f"图谱目录不能是软链接或文件：{folder}")
        if folder.exists():
            hide_directory(folder)
    cli.Path = GraphPath
    detect._SKIP_DIRS.update({HIDDEN, LEGACY})
    if command in {"update", "watch"}:
        manifest = target / HIDDEN / "manifest.json"
        detect.save_manifest = partial(detect.save_manifest, manifest_path=str(manifest))
    defaults(command, args)
    sys.argv[1:] = [command, *args]
    try:
        return cli.main()
    finally:
        if os.name == "nt":
            for root in {target, output}:
                if (root / HIDDEN).is_dir():
                    hide_directory(root / HIDDEN)


# 转发原始 CLI。只有受管目录、已有隐藏图谱或显式调用才启用新路径。
def main():
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    args = sys.argv[2:]
    if command == "--jobs-repos":
        if sys.platform != "darwin":
            raise SystemExit("新仓自动监听仅适用于 macOS。")
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(SOURCE.parent))
        import repo_monitor
        return repo_monitor.main(args)
    if command == "--jobs-help":
        print(__doc__)
        print("--jobs-install / --jobs-restore  切换或还原本用户的 uv 入口软链接")
        print("--jobs-repos install / status / uninstall / ensure PATH  管理 macOS 新仓监听")
        print("--jobs-python  输出已核对版本的 Graphify 解释器路径")
        print("--jobs-hide [项目根目录]  对已有 .graphify-out 补设 Windows 隐藏属性")
        print("其余参数转交 graphifyy 0.8.20。不会自动安装依赖。")
        return
    if command == "--jobs-hide":
        if len(args) > 1:
            raise SystemExit("用法：--jobs-hide [项目根目录]")
        hide_directory(Path(args[0] if args else ".").resolve() / HIDDEN)
        return
    if command == "--jobs-restore" and not args:
        return switch_entry(False)
    target, output = roots(command, args)
    scopes = [(Path.home() / "Documents" / name).resolve() for name in ("GitHub", "Github")]
    setting = os.environ.get("GRAPHIFY_OUT")
    managed = (
        Path(sys.argv[0]).name != "graphify"
        or setting == HIDDEN
        or any((root / HIDDEN).is_dir() for root in {target, output})
        or any(root.is_relative_to(scope) for root in {target, output} for scope in scopes)
    )
    upstream = tool_bin() / "graphify"
    if managed and command in {"--help", "-h", ""} and setting in (None, HIDDEN):
        print("Jobs · 项目图谱使用 .graphify-out/。下方为上游帮助，路径适配见 graphify --jobs-help。", file=sys.stderr)
    if Path(sys.argv[0]).name == "graphify" and not command.startswith("--jobs-"):
        if command not in COMMANDS or not managed or setting not in (None, HIDDEN):
            os.execv(upstream, [str(upstream), *sys.argv[1:]])

    python = tool_bin() / ("python.exe" if os.name == "nt" else "python")
    if python.is_file() and Path(sys.executable).parent.resolve() != python.parent.resolve():
        os.execv(python, [str(python), "-I", "-B", str(SOURCE), *sys.argv[1:]])
    try:
        version = metadata.version("graphifyy")
    except metadata.PackageNotFoundError:
        raise SystemExit(f"请先安装 graphifyy=={VERSION}。") from None
    if version != VERSION:
        raise SystemExit(f"当前 graphifyy 为 {version}，请先核对 {VERSION} 的路径适配。")
    if command == "--jobs-python" and not args:
        print(sys.executable)
        return
    if command == "--jobs-install" and not args:
        return switch_entry(True)
    if command in COMMANDS and setting in (None, HIDDEN):
        return run_hidden(command, args, target, output)
    from graphify.__main__ import main as upstream_main
    return upstream_main()


if __name__ == "__main__":
    sys.exit(main())
