# Jobs 的 [**Graphify**](https://github.com/safishamsi/graphify) 隐藏目录入口

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、恢复和使用](#setup)
- [二、路径与迁移](#scope)
- [三、macOS 新仓自动配置](#repo-monitor)
- [四、核验与还原](#restore)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

[JobsGraphify.py](./JobsGraphify.py) 为 `graphifyy==0.8.20` 提供 `.graphify-out/` 读写入口，依赖 [**Python**](https://www.python.org/) 和已安装的 Graphify。把 [**JobsSkills**](https://github.com/JobsKits/JobsSkills) 放在 `~/.agents/skills` 后，按平台恢复命令。工具不会自动下载依赖、提交文件或重建已有图谱。

## 一、<span id="setup">恢复和使用</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- macOS 和 Linux 使用 [**uv**](https://docs.astral.sh/uv/) 独立工具环境时，在已安装 `graphifyy==0.8.20` 的机器运行一次。仅切换属于该工具的 `~/.local/bin/graphify` 软链接。安装包和其他命令保持原样。遇到同名普通文件或未知链接时停止，可直接用 `python3` 调用脚本。

  ```shell
  adapter="$HOME/.agents/skills/jobs-git-repository/JobsGraphify.py/JobsGraphify.py"
  python3 "$adapter" --jobs-install
  graphify --jobs-help
  graphify --jobs-python
  ```

- 在项目根目录按需执行下面的命令。`update` 会更新本地代码图、缓存、报告和清单，已有文档图谱应先备份。`query` 和 `explain` 用于读取已有图谱。

  ```shell
  graphify update .
  graphify query "启动流程"
  graphify explain "AppDelegate"
  ```

- Windows 直接用 `py` 调用同一脚本。已有图谱可单独补设 Hidden 属性，首次生成与后续访问也会检查该属性。仅处理图谱目录本身，保留其他属性，遇到重解析点时停止。无需替换 `graphify.exe`。

  ```powershell
  $adapter = Join-Path $HOME '.agents\skills\jobs-git-repository\JobsGraphify.py\JobsGraphify.py'
  py $adapter --jobs-hide .
  py $adapter query "启动流程"
  ```

## 二、<span id="scope">路径与迁移</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 通过用户级命令调用时，`~/Documents/GitHub` 下的项目及已经包含 `.graphify-out` 的目标自动启用。其他位置首次生成时可直接调用脚本。显式设置其他 `GRAPHIFY_OUT` 值时沿用上游行为。
- 在旧仓库先停止监听，确认只有 `graphify-out/` 一份数据，再将整个目录改名为 `.graphify-out/`。若两份并存，先核对各自内容和来源，避免覆盖。批量处理 `~/Documents/GitHub` 时跳过顶层 `3rd/` 和 `IM/`，其余 Git 工作树分别建立隐藏目录。存量自管仓库在 `.gitignore` 中排除新旧目录，已有第三方工作树和 Skills 备份保留本地 `info/exclude`。核对已跟踪产物后仅取消跟踪，保留本地数据。新克隆的仓库需在本机重建图谱。博客、文档打包和图谱自身扫描也跳过这两种目录。Windows 的隐藏属性需在每台机器本地设置。
- `update`、`watch`、`extract`、`cluster-only` 和 `cache-check` 统一使用隐藏目录。`update` 省略路径时使用当前工作目录，避免指向旧机器。`extract --out DIR` 在 `DIR/.graphify-out` 中保存图谱，源码缓存仍位于扫描根。`watch` 需要工具环境已有 `watchdog`。`extract` 的语义分析可能将输入发给所选后端，执行前确认数据允许发送。
- `query`、`path`、`explain`、`affected`、`diagnose`、`tree`、`export`、`merge-graphs`、`benchmark`、`save-result` 等沿用上游参数。默认图谱为 `.graphify-out/graph.json`，问答存入 `.graphify-out/memory/`。显式传入的 `--graph` 等文件参数优先。
- 上游 Skill 中的输出目录按 `.graphify-out/` 解析。优先使用此入口，独立 Python 片段需显式传入隐藏目录及 `manifest_path`。从 `--jobs-python` 获取当前解释器，不使用旧机留下的 `.graphify_python`。直接调用上游可执行文件、`python -m graphify` 或独立 Git 钩子不会经过此入口。

## 三、<span id="repo-monitor">macOS 新仓自动配置</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [监听模块](./repo_monitor.py)通过系统文件事件识别登录后在 `~/Documents/GitHub` 下新建的 Git 工作树，包括 `git init`、克隆、子模块和链接工作树。只按顶层名称排除 `3rd/` 和 `IM/` 及其子树。`JobsDocs/IM/` 等项目内同名路径照常处理。遵循批量处理约定，跳过 Git 内部数据、图谱及 `node_modules`、`Pods`、`.dart_tool`、`build`、`DerivedData` 等生成目录。
- 监听器核对本层 `.git` 和实际工作树根目录，创建空的 `.graphify-out/`，在根目录 `.gitignore` 中补齐 `.graphify-out/` 和 `graphify-out/`。保留原规则、换行及已有图谱，不扫描源码、不生成图谱、不修改 Git 索引。新克隆的仓库可能因此出现一项本地改动。已跟踪的上游文件仍会被跟踪。
- 首次安装或更新本工具后运行下列命令。需要当前用户的图形登录会话和已有的 [**Xcode**](https://developer.apple.com/xcode/) 命令行工具，包括 `/usr/bin/python3`、`git` 和 `clang`。使用系统框架及 Python 标准库，独立于 Graphify 工具包。若系统询问，允许 `JobsGraphifyRepos` 访问「文稿」即可。

  ```shell
  graphify --jobs-repos install
  graphify --jobs-repos status
  ```

- [本机启动器](./repo_host.c)和 Python 文件打包在 `~/Library/Application Support/Jobs/GraphifyRepos/JobsGraphifyRepos.app` 并在本机签名。登录任务为 `~/Library/LaunchAgents/com.jobs.graphify-repos.plist`。事件进度保存在工具目录，服务重启时从事件记录续接。仅在系统报告丢失事件时补扫。状态和跳过原因写入 `~/Library/Logs/com.jobs.graphify-repos.log`。
- 后台更新有短暂延迟。需要在首次暂存前立即生效时，在目标仓库根目录执行下列命令。自动化脚本可将 `.` 替换为仓库路径。未切换 uv 入口时，用 `python3 "$adapter"` 代替 `graphify`。

  ```shell
  graphify --jobs-repos ensure .
  git check-ignore -v -- .graphify-out/graph.json graphify-out/graph.json
  ```

- `graphify --jobs-repos uninstall` 停止服务并移除登录项，保留本机工具、日志、忽略规则和各仓库数据。`--jobs-restore` 只还原 Graphify 命令链接，两项可独立管理。

## 四、<span id="restore">核验与还原</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 在临时项目放一份小型源码，用 `graphify update .` 生成后检查 `.graphify-out/graph.json` 和 `.graphify-out/manifest.json`。执行 `graphify cluster-only .`，再用 `graphify explain` 查询已知符号，确认未生成可见的 `graphify-out/`。输出和错误直接送到终端，保留上游退出状态。
- `graphify --jobs-restore` 将用户级软链接切回 uv 原命令，保留全部图谱。移动或移除本脚本前先还原。重装 uv 工具后重新核对 `graphify --jobs-help`。上游版本不匹配时，先复查输出目录、清单和扫描排除，再重新启用适配。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
