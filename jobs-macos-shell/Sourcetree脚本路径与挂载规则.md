# Jobs [**Sourcetree**](https://www.sourcetreeapp.com/) 脚本路径与挂载规则

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、固定双位置与同步验证](#dual-locations)
- [二、菜单挂载与安装入口同步](#action-installation)
- [三、异常启动路径的寻址](#script-location)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本附件承载 Jobs 的 Sourcetree 自定义动作脚本固定双位置、菜单安装和寻址规则。新增、修改或重命名相关脚本、动作登记或安装配置时必须读取；通用运行环境、交互与日志兼容规则继续执行 [Shell 主 Skill](./SKILL.md)。

## 一、<span id="dual-locations">固定双位置与同步验证</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- MacOS 自定义动作脚本固定采用双位置维护。运行库根为 `~/SourceTree.command`（本机 `/Users/jobs/SourceTree.command`），备灾库根为 `/Users/jobs/Documents/GitHub/JobsGenesis/JobsCommand@SourceTree`。新增、修改或重命名脚本包时，按 `SourceTree@MacOS/` 下的相同相对路径，同步两边的 `.command`、`README.md` 和脚本行为文档。
- MacOS 安装器默认将运行库发布到 `~/SourceTree.command`，菜单关联其中的 `SourceTree@MacOS`。仓库中的同名平台目录用于维护、备灾和安装来源。运行库须通过校验后才更新菜单。运行库缺失、不可写或未同步时先修复或停止，不能把菜单回退挂到仓库、旧备份或指回仓库的软链接。
- `~/JobsCommand@SourceTree` 是迁移前的运行库路径，作为旧动作识别与回退依据。迁移时保留旧目录和其已有改动，Windows 安装位置继续由其平台安装器确定。
- 双位置同步后必须使用 `cmp` 或内容哈希确认对应文件完全一致；修改 `.command` 时，还必须对运行副本与备灾副本分别执行 `zsh -n`。任一位置缺失、内容不一致或语法校验失败，都不能视为任务完成。

## 二、<span id="action-installation">菜单挂载与安装入口同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 新增或修改 Sourcetree 脚本的默认完成定义必须包含“已经实际挂载到当前用户 Sourcetree 自定义操作”：同时更新脚本包内和 `~/Library/Application Support/SourceTree/actions.plist` 中的动作配置，确保动作目标指向运行副本、仓库动作参数为 `$REPO`，并在 Sourcetree 运行时完成重载验证。只交付脚本、README 或待用户手工配置步骤，一律不能标记完成。
- 新增、修改或重命名动作时，必须同步关联 `【MacOS】安装SourceTree自定义菜单.command/` 内安装脚本的动作登记、`actions.plist` 模板及 `README.md`，再对齐运行库、仓库备灾库与当前用户菜单；不能只修改当前用户菜单而让新电脑安装遗漏动作。动作登记按稳定脚本路径补齐默认项，更新已有项保留用户标题；重命名时同步旧路径迁移，不遗留重复动作。
- [**Codex**](https://openai.com/codex) 负责动作目标路径、参数、仓库／文件动作类型、执行权限、双位置脚本副本和配置安装。已登记动作以稳定目标路径作匹配依据。显示及窗口行为遵循[桌面应用安装与启动](../jobs-gui/references/shell/桌面应用安装与启动.md#single-terminal-dispatch)。
- 修改任何现行 `actions.plist` 前必须创建带时间戳的可恢复备份；修改后校验 plist 可解档、动作唯一、目标脚本存在且可执行。Sourcetree 正在运行时按安全方式重启或重新加载，再从当前用户配置中反查动作名称、`$REPO` 参数和目标路径，证明菜单已经挂载。
- 纠正旧运行库或备灾库路径时，以相对脚本路径匹配既有 Jobs 动作，只迁移受影响的目标字段，保留用户标题、参数、窗口选项、排序和无关动作。读回时须核对真实目标位于选定运行库内；已经正确的菜单可以直接验证。

## 三、<span id="script-location">异常启动路径的寻址</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `SCRIPT_DIR` 不能只依赖 `dirname "$0"`；当 `$0` 不是绝对路径时，SourceTree 动作从 `~/SourceTree.command/SourceTree@MacOS/脚本名/脚本名` 找回自身目录。维护者直接运行仓库脚本时可从真实脚本位置解析仓库内的配套文件。运行时自述使用内置文本。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
