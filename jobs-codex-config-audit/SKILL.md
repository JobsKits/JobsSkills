---
name: jobs-codex-config-audit
description: 当任务涉及 Codex 的 AGENTS.md、用户级 Skills、JobsCodexConfigs / JobsSkills 仓库关系、规则去重压缩、语义防回退、中文数字序号、专有名词链接、子模块一致性或每周配置巡检时使用。
---

# Jobs [**Codex**](https://openai.com/codex) 配置审计

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、唯一配置源与允许范围](#jobs-toc-heading-2)
  - [1.1、分开维护两个标准仓库](#jobs-toc-heading-3)
  - [1.2、先保护已有工作区](#jobs-toc-heading-4)
- [二、“去重但不减能力”的硬边界](#jobs-toc-heading-5)
  - [2.1、先建立语义账本，再决定是否删除](#jobs-toc-heading-6)
  - [2.2、允许压缩的内容](#jobs-toc-heading-7)
  - [2.3、禁止以“去重”为名删除](#jobs-toc-heading-8)
- [三、Markdown 防回退基线](#jobs-toc-heading-9)
  - [3.1、正文列表优先小黑点，必要编号保留中文顿号](#jobs-toc-heading-10)
  - [3.2、固定名词链接必须保留](#jobs-toc-heading-11)
  - [3.3、独立文档结构](#jobs-toc-heading-12)
- [四、审计工作流](#jobs-toc-heading-13)
  - [4.1、运行只读审计](#jobs-toc-heading-14)
  - [4.2、人工判断语义重复](#jobs-toc-heading-15)
  - [4.3、做最小编辑](#jobs-toc-heading-16)
  - [4.4、验证编辑结果](#jobs-toc-heading-17)
- [五、仓库、子模块与注入一致性](#jobs-toc-heading-18)
  - [5.1、维护原则](#jobs-toc-heading-19)
  - [5.2、部署后验证](#jobs-toc-heading-20)
- [六、每周任务的完成定义](#jobs-toc-heading-21)
  - [6.1、每周审计必须输出](#jobs-toc-heading-22)
  - [6.2、每周审计不得自动做](#jobs-toc-heading-23)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本技能维护 Jobs 的 [**Codex**](https://openai.com/codex) 全局指导与专项 Skills。目标是减少重复上下文、修正文档规范漂移，并保持 `JobsCodexConfigs`、`JobsSkills`、子模块指针和用户级运行位置的边界清晰；“压缩”只能消除表达重复，不能删除触发条件、工程边界、例外、验证步骤或 Jobs 特征。

## <span id="jobs-toc-heading-2" data-jobs-toc="v2">一、唯一配置源与允许范围 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-3" data-jobs-toc="v2">1.1、分开维护两个标准仓库 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

审计配置前必须先读取同目录附件 [配置路径与核验命令](./配置路径与核验命令.md#config-sources)，据其定位全局指导标准源、现行 Skills 工作树和父仓挂载；全局与专项规则分别维护，保留现行基准及单向部署边界。

审计本机路径或跨位置联动规则时，读取 [维护结对索引](./维护结对索引.md) 并按各条原规范核验触发、方向和例外。新增或调整结对时同步该索引。

### <span id="jobs-toc-heading-4" data-jobs-toc="v2">1.2、先保护已有工作区 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

审计开始先按 [工作区只读检查](./配置路径与核验命令.md#workspace-checks)核对两个仓库的状态与差异。

已有改动属于用户。只修改本任务命中的规则，不回滚、不覆盖、不借审计顺手重写其它 Skill。

## <span id="jobs-toc-heading-5" data-jobs-toc="v2">二、“去重但不减能力”的硬边界 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-6" data-jobs-toc="v2">2.1、先建立语义账本，再决定是否删除 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

每条候选重复规则先拆为六个字段：

| 字段 | 必须保留的内容 |
| --- | --- |
| 触发条件 | 什么任务、文件或目录命中 |
| 必须动作 | Codex 实际要做什么 |
| 禁止边界 | 绝对不能做什么 |
| 例外 | 什么情况下不应用 |
| 验证 | 怎样证明动作完成且没有回退 |
| 所有权 | 规则应该归 AGENTS 还是哪个 Skill |

只有六个字段都能在保留位置找到等价表达，才允许删除重复句。找不到等价承载时保留原规则并标记为“有意重复”。

### <span id="jobs-toc-heading-7" data-jobs-toc="v2">2.2、允许压缩的内容 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

- 同一文件中连续出现、语义完全相同的句子。
- 只重复口号、背景或显而易见解释，不携带行为约束的段落。
- AGENTS 中已经由专项 Skill 完整承载的实现细节；AGENTS 保留触发索引和全局边界。
- 多个 Skill 中完全相同的 [**Markdown**](https://markdown.cn) 外观规则；收口到 `jobs-markdown-docs`，专项 Skill 只保留必须遵守该规范的声明。

### <span id="jobs-toc-heading-8" data-jobs-toc="v2">2.3、禁止以“去重”为名删除 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

- Jobs 代码所有权边界与第三方排除规则。
- `JobsCodexConfigs`、`JobsSkills`、子模块指针和现行基准工作树的方向。
- `.command` 防误触、自述、日志、安装 / 更新确认和 `main` 入口规则。
- <u>[**Swift**](https://www.swift.org/)</u> / [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) DSL、“一镜到底”和返回对象类型约束。
- Markdown 首次出现专有名词的固定官方链接。
- 普通正文列表优先使用小黑点、必要中文编号使用顿号 `、` 的书写习惯。
- 构建、语法、Dry Run、[**Sourcetree**](https://www.sourcetreeapp.com/) 或 [**CodeGraph**](https://github.com/colbymchenry/codegraph) 等验证步骤。
- 规则中的例外，例如带行尾注释的 `return` 不应用 `};return`。

这些内容即使在多个文件中看似相近，也可能处在不同触发范围；没有完成语义账本前不得合并。

## <span id="jobs-toc-heading-9" data-jobs-toc="v2">三、Markdown 防回退基线 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-10" data-jobs-toc="v2">3.1、正文列表优先小黑点，必要编号保留中文顿号 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

普通正文步骤、并列说明和操作清单按 [Markdown 主规则](../jobs-markdown-docs/SKILL.md)优先使用无序列表：

```markdown
- 先检查运行环境。
- 再执行当前任务。
```

需要表达顺序时保留排列先后，并用文字说明；不以旧的中文数字步骤习惯将小黑点改回编号。只有编号被引用、属于固定条款或用户明确要求时保留必要编号，中文编号使用顿号 `、`。已有章节标题编号、版本号、域名、小数、代码、命令输出及外部原文保持原意，不机械改写；只处理本任务范围内的文档。

### <span id="jobs-toc-heading-11" data-jobs-toc="v2">3.2、固定名词链接必须保留 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

审计至少确认 `jobs-markdown-docs/SKILL.md` 仍存在下列固定表项：

- `[**Swift**](https://www.swift.org/)`
- `[**Codex**](https://openai.com/codex)`
- `[**Understand Anything**](https://github.com/Lum1104/Understand-Anything)`
- `[**Markdown**](https://markdown.cn)`
- `[**Xcode**](https://developer.apple.com/xcode)`

固定表存在只是第一层；独立技术文档正文第一次出现这些名词时仍应补链。代码块、命令、路径、文件名和变量名中的字面量不加链接。

### <span id="jobs-toc-heading-12" data-jobs-toc="v2">3.3、独立文档结构 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

`AGENTS.md` 和 Jobs 本人维护或已明确接管的每个 `SKILL.md` 至少检查；第三方实体目录与外援软链接只核对清单、来源和 [**Git**](https://git-scm.com/) 边界，不把 Jobs 文档样式强加给上游内容：

- YAML front matter 仅对 `SKILL.md` 强制，且必须位于第一行。
- 一级标题、2D 封面、`[toc]`、分隔线和前言顺序正确。
- 正文二级标题从 `## 一、` 连续编号。
- 三级标题使用 `### 1.1、`。
- 底部保留“我是有底线的”回顶锚点。

## <span id="jobs-toc-heading-13" data-jobs-toc="v2">四、审计工作流 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-14" data-jobs-toc="v2">4.1、运行只读审计 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

先执行本 Skill 自带脚本：

```shell
zsh ./jobs-codex-config-audit/scripts/audit_codex_configs.zsh
```

脚本只读输出结构、中文句号序号、固定链接、防重复候选、两个仓库状态和子模块指针差异；它不会自动删除、修改、提交或部署文件。

### <span id="jobs-toc-heading-15" data-jobs-toc="v2">4.2、人工判断语义重复 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

对脚本给出的候选项逐条检查：

1、同一条规则是否只是表达相近，实际适用范围不同。

2、是否一个是全局边界，一个是专项落地步骤。

3、是否一个包含另一个没有的例外或验证。

4、删掉后，单独加载目标 Skill 时是否仍能完成任务。

5、把保留位置和搜索证据写进审计结论。

### <span id="jobs-toc-heading-16" data-jobs-toc="v2">4.3、做最小编辑 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

- 全局行为留在 `AGENTS.md`，细节放对应 Skill。
- 一条规则只选一个主归属；其它位置保留短触发引用，不复制全文。
- Jobs 自有界面规则及其平台实现、业务体验、动效和验收附件统一维护在 [GUI Skill](../jobs-gui/SKILL.md)。对应的语言、脚本和工程 Skill 在命中时引用该入口。
- Jobs 自有 Skill 中绑定具体仓库、文件位置或本机固定路径的专项内容，提取为原 Skill 文件夹内、与 `SKILL.md` 同级的独立 `.md` 附件；通用规则留在主文件，原位置保留相对链接与“命中什么范围时必须读取”的入口。附件不是新 Skill，不另建同名 Skill 文件夹；同类路径规则优先合并进已有附件。
- 提取时保留完整适用范围、动作、禁止边界、例外与验证，修正跨文件链接并独立重排标题编号；不机械拆出通用目录约定、代码示例或资源引用，也不改动第三方 Skill。
- 不为了减少行数把清晰步骤压成含糊长句。
- 长文件只有在触发范围清晰且可以独立加载时才拆分 reference；不要把关键硬约束藏到不会被读取的文件。

### <span id="jobs-toc-heading-17" data-jobs-toc="v2">4.4、验证编辑结果 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

按同目录附件的 [规则校验与差异检查](./配置路径与核验命令.md#validation-commands)执行 Skill 校验、Shell 语法、只读审计和两个仓库的 Diff 检查。

必须人工阅读最终 Diff，确认没有把“减少字数”误当成“完成优化”。

## <span id="jobs-toc-heading-18" data-jobs-toc="v2">五、仓库、子模块与注入一致性 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-19" data-jobs-toc="v2">5.1、维护原则 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

全局规则在 `JobsCodexConfigs/AGENTS.md` 中维护，专项规则以现行 `JobsSkills` 运行态工作树为基准。日常新增、修改或删除 Skills 只维护运行态，不直接编辑备份态，也不把运行态文件复制过去，不以两态一致作为任务完成条件。备份态只在首次使用时用于环境部署，后续配置更新通过 Git 拉取；具体保护与核验见附件的[首次部署与 Git 拉取核验](./配置路径与核验命令.md#deployment-checks)。旧人工双向复制入口不再作为备份态的日常更新方式，也不因日常修改或审计差异自动部署、拉取或补齐备份。只有用户明确授权版本发布时，才先单独提交、推送子仓，再更新父仓 `skills` gitlink；父仓仍不直接跟踪 Skills 文件。

每次新增或修改全局 `AGENTS.md`，必须在同一任务结束前按标准源同步到附件指定的运行态目标并执行 `cmp`，不能仅报告差异后留待用户提醒。同步前保留已有改动，运行态有效独有规则先并回标准源；AGENTS 部署不触发 Skills 备份，部署与拉取均不授权 Git 提交、推送或 gitlink 更新。

配置注入脚本只部署 `AGENTS.md`，并扫描现行 `JobsSkills` 生成受控注册块；不复制、删除或覆盖 `JobsSkills` 工作树。

### <span id="jobs-toc-heading-20" data-jobs-toc="v2">5.2、部署后验证 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

必须按 [首次部署与 Git 拉取核验](./配置路径与核验命令.md#deployment-checks)比较 AGENTS 字节一致性，并核对 Skills 远端及父仓子模块指针；本次实际执行首次环境部署或 Git 拉取时，另核验目标仓库、版本与工作区状态，不要求运行态与备份态文件一致。

备份子模块的 HEAD 和工作区文件允许落后于运行态，不因日常修改或审计发现差异而自动补齐；审计时报告两者提交号，不直接修改备份文件，不以提交号或文件差异触发复制、提交或拉取，也不得用落后的子模块反向覆盖现行基准。

## <span id="jobs-toc-heading-21" data-jobs-toc="v2">六、每周任务的完成定义 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

### <span id="jobs-toc-heading-22" data-jobs-toc="v2">6.1、每周审计必须输出 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

- `JobsCodexConfigs` 与 `JobsSkills` 两个 Git 状态和本轮明确修改范围。
- 结构违规、中文序号违规和固定链接基线结果。
- 重复候选及“合并 / 保留为有意重复”的判断。
- 被修改规则的语义账本和防回退说明。
- Skill 校验、Shell 语法和 Diff 检查结果。
- `AGENTS.md` 部署一致性、`JobsSkills` 远端与子模块指针；本次实际执行首次环境部署或 Git 拉取时另报版本与工作区核验结果，否则注明“本轮未执行部署 / 拉取”，不将备份落后列为待补同步事项。

### <span id="jobs-toc-heading-23" data-jobs-toc="v2">6.2、每周审计不得自动做 <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a></span><!-- jobs-toc:heading-end -->

- 不删除未知 Skill、第三方 Skill 或插件缓存。
- 不修改 `.codex/skills/.system` 与插件安装目录。
- 不提交、不推送、不清理工作区。
- 不把临时观察写进永久规则。
- 不因“本周无变化”制造格式性改动。

无安全可合并项时，结论应是“审计完成，无需修改”，而不是为了让任务看起来有产出而删内容。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
