---
name: jobs-objective-c-pods
description: 当任务涉及 Objective-C 语法、系统类创建工厂、本地 Pods、Core/Support/Resource、OC 版 JobsByPods 到 JobsProds 的同步、Pod 拆分、JobsDefineProperty、JobsOCDSL、JobsModelDSL、JobsBlock、import 排序或 Xcode Markdown 引用时使用。
---

# Jobs [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 与本地 [**Pods**](https://cocoapods.org/) 工程规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、Objective-C / 本地 Pods 工程规范](#objective-c-local-pods)
  - [1.1、工程背景与目录边界](#project-boundaries)
  - [1.2、文件组织与类边界](#file-organization)
    - [1.2.1、switch / case 分支注释](#switch-case-comments)
    - [1.2.2、工程占位文件](#xcode-git-placeholder)
  - [1.3、Core / Support 文件夹职责](#core-support-boundaries)
  - [1.4、头文件引用边界](#header-boundaries)
  - [1.5、本地 Pod 拆分策略](#pod-splitting)
    - [1.5.1、JobsDefineProperty.h 属性宏覆盖](#property-macros)
  - [1.6、Pod README 同步规则](#pod-readme-sync)
    - [1.6.1、OC 双工程文档与公共 CodeSnippets 强制同步](#api-snippets-sync)
  - [1.7、依赖报告与循环引用校正](#dependency-reports)
  - [1.8、ScriptsByPods 脚本约定](#pod-scripts)
  - [1.9、可读性优先的提行与缩进](#readable-layout)
  - [1.10、Jobs DSL 总体思想](#dsl-principles)
    - [1.10.1、0 / 1 入参功能方法统一 Block 化](#functional-block-apis)
  - [1.11、\*.h 头文件 #import 排序](#header-import-order)
  - [1.12、Xcode 工程里的 Markdown 文档引用](#xcode-markdown)
  - [1.13、安装与构建挂载脚本的 README 同步](#build-script-readme-sync)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本技能由 `💻JobsCodexConfigs/AGENTS.md` 拆分而来，保留原有 Jobs 工作规范。只有当前任务命中本技能描述时才加载本文件，避免把所有细则长期塞进全局上下文。

安装 CocoaPods CLI 或获取公共 Specs 与 Pod 源码时，按实际渠道预置国内镜像并保留工程锁文件与私有源。见 [CocoaPods 下载回退](../jobs-macos-shell/SKILL.md#cocoapods-network-routing)。

涉及界面实现时，加载 [Objective-C GUI 实现规范](../jobs-gui/references/platforms/objective-c.md)。

主题角色接入既有 JobsThemeCenter、JobsThemeColor 和宿主主题资源。旧主题包缺少新角色时提供可读回退，控件继续通过原 API 取色。 主题交互见[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。

## 一、<span id="objective-c-local-pods">[**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) / 本地 Pods 工程规范</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 1.1、<span id="project-boundaries">工程背景与目录边界</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 本规范默认服务 Jobs 的 [**OC**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 工程，尤其是把原工程里的本地代码逐步提取为本地管理 Pods 的场景。
- 涉及 <u>[**Swift**](https://www.swift.org/)</u> 基础工程、OC 新工程或 OC 老工程时，必须先读取同目录附件 [项目路径与同步映射](./项目路径与同步映射.md#ios-project-roots)，定位工程并执行其中的新旧工程映射、双侧同步和集成形态例外；不能因只点名单侧而跳过另一侧。
- OC 新项目里“Jobs 自己写的代码”定义为主工程 + `JobsByPods/` 下 Jobs 自建本地 Pods；排除根目录 `Pods/`、`JobsByPods/ManualByOCPods@Pods/` 和确认的外援第三方源码。扫描、批改、回归和编译都按这个边界执行。
- OC 修改前必须确认文件所有权：标准 Jobs 文件头、仓库历史或用户明确指定可以作为 Jobs 自有 / 已接管维护的依据，仅有 `Jobs*` 目录名或位于本地 Pod 内不能单独证明所有权。批处理脚本统一检查源码前 100 行：必须存在 `Created by Jobs`，同时出现其它 `Created by` 或非 Jobs `Copyright` 就排除；`.m` / `.mm` 存在同名头时还要联查头文件所有权，防止只改到被换过文件头的外援实现。文件头、版权、路径或上游来源显示为他人编写的 Pod 源码、供应商源码、生成代码一律不改；所有权不明确时先排除并报告，只有用户明确点名授权后才处理。该边界同时覆盖 OC 新工程和 OC 老工程，脚本复用 `scripts/jobs_oc_ownership.rb`，不得各写一套宽松判定。
- 当文件头与路径 / 仓库历史冲突时，按更严格的外援边界处理：不能因批量统一过 `Created by Jobs` 文件头，就把 `Pods`、`ManualByOCPods@Pods`、`PodsManual`、`Manual_Add_ThirdParty`、应用内 `App工具类/3rd`或已确认的上游 Demo（如 `Demo@Excel/Excel-SpreadsheetView`、`Demo@CoreTextLearning`）误认为 Jobs 自有源码。这些路径是 `jobs_oc_ownership.rb` 的硬排除项；若用户确实要接管某一份外援源码，必须单独点名并手工审核，不通过全局脚本放宽。
- 所有本地管理的 Pod 默认位于项目根目录 `JobsByPods` 文件夹下，每个 Pod 文件夹命名统一为 `Pod名@Pods`。
- 外源性 Pod 本地化后，统一放入 `JobsByPods/ManualByOCPods@Pods` 管辖。第三方来源信息要保留，只做本地托管适配，不抹掉上游痕迹。
- `JobsByPods/ManualByOCPods@Pods/Texture` 是明确的重型第三方 Pod 豁免项，不套用 Jobs 自建 Pod 的 `Core` / `Support` / `Resource`、根聚合头、`JobsPodspecKit.rb` 和 podspec 扁平化规范，也不因全量本地 Pod 整理而移动或改写其上游目录、源码、资源与 subspec。只有用户明确点名修改 `Texture` 本身时才进入该目录，并继续以保留上游结构为优先。
- `JobsByOCPods` 是最初提取出来的本地 Pod，也是后续本地 Pods 分离时的源头参照。遇到缺文件、缺宏、缺分类、缺辅助类时，优先回到 `JobsByOCPods` 找源头，再迁移到目标 Pod 的合适位置。
- 工程最初能完整编译通过的前提，是尚未把部分本地写法提取成多个本地 Pod。拆分后，每个 Pod 实际上成为独立工程，只是通过同一个 `xcworkspace` 协同管理，因此编译器会提高跨域访问门槛，暴露头文件、模块化、依赖边界和循环引用问题。
- 处理编译错误时，不要只追求“先编过”。要判断错误是不是由本地 Pod 化后的边界变化引起：头文件暴露层级、`Core` / `Support` 归属、podspec 依赖、聚合头、`HEADER_SEARCH_PATHS`、循环依赖，都要一起看。
- Jobs 自己维护的 [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 文件（`*.h` / `*.m` / `*.mm`）顶部注释必须使用完整 Jobs 模板：第一行文件名，第二行模块名，第三行空注释行，第四行 `Created by Jobs on yyyy年M月d日，星期X.`。新建文件、迁移文件、整理旧文件或用户点名头注释不规范时，都要补齐；不要保留只有文件名和模块名的简化头。文件头注释区域和 `#import` 导入区域之间必须保留一个空行，不能让注释块的最后一行 `//` 紧贴 `#import`。

  ```objc
  //
  //  JobsClass.h
  //  JobsClass
  //
  //  Created by Jobs on 2026年5月13日，星期三.
  //

  #import "JobsClass.h"
  ```

- 模板中的文件名必须匹配当前文件真实名称，例如 `PDFView+DSL.m`；模块名优先写当前类、分类或所属 Pod / 模块的稳定名称，不确定时先参考同目录同类文件，不要机械写成占位的 `JobsClass`。

### 1.2、<span id="file-organization">文件组织与类边界</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每个 Demo 列表有自己的真实目录。列表 Cell 如果再打开一级列表，就再建该子列表目录，逐层归档，直到能单独运行的最小 Demo。
- 每个最小 Demo 的页面、专用模型、控件和资源集中在一个功能目录，允许直接用列表名称命名中文目录。公共组件按共同职责归位。导航栏只显示通顺的功能名称，去掉冗余的「Demo」或「的 Demo」，保留类名、测试标识和导航路由。
- 最小 Demo 目录内仍按类或分类的完整基名存放对应 `.h` / `.m` / `.mm`。

- 默认坚持“一个文件一个类”。除非是 `NS_INLINE`、小型 `typedef`、私有枚举、协议声明、极短生命周期的匿名 category，或者确实必须和主类共生的编译期兼容声明，否则不要把多个 `@interface` / `@implementation` 写进同一个 `.h` / `.m` 文件。
- 拆出来的类必须使用真实类名文件名、完整 Jobs 文件头、独立 `@interface` / `@implementation`，公开 API 放 `.h`，实现细节留 `.m`。不要为了省事写在调用方 `.m` 顶部形成“局部类”。
- Jobs 自维护 OC 源码的每组 `*.h` / `*.m` / `*.mm` 必须按完整基名建同名文件夹统一管理，同一组文件放在同一个文件夹内；分类保留 `+Category` 全名。此约定覆盖新旧主工程、Demo、测试支持及本地 Pod 的 `Core` / `Support`，不能因同层只有一组而平铺；Pod 根聚合头仍按下文入口头规则放置。
- 新增、移动或重命名 [**Xcode**](https://developer.apple.com/xcode) 主工程源码时，必须同步检查并更新 `*.xcodeproj/project.pbxproj` 的文件引用、Build Phases、文件同步组的例外清单与 target membership；属于本地 Pod 时，按 Pod 目录、podspec、README 和 `pod install` 规则处理。迁移后核对真实文件存在、旧引用已清理且编译归属保持正确；不能只改磁盘或只改虚拟组，也不能长期用 `Recovered References`、`Jobs Stability Support` 等临时根组代替按职责归档。
- Jobs 自建 Pod 的磁盘根目录统一为 `Pod名@Pods`：`Core` 必须存在，`Support` / `Resource` 按需创建，不强制空目录；入口头、podspec、README、LICENSE 放在根目录，不放进 `Core` / `Resource`。[**CocoaPods**](https://cocoapods.org/) 的 `Development Pods > Pod名` 只是展示分组，不能当成真实资源目录。
- `Core` 只放代码，同样执行上述完整基名目录规则。例如 `Core/JobsFuseAnimation/JobsFuseOuterRingConfig/JobsFuseOuterRingConfig.h` 和 `Core/JobsFuseAnimation/UIView+JobsFuseAnimation/UIView+JobsFuseAnimation.h`。
- 聚合头 / 模块入口头必须放在 `Pod名@Pods/` 根目录，和 `Core` / `Resource` / `Support` 齐平。入口头一般使用 `Pod名.h`；若 `Core/Pod名/Pod名.h` 带同名 `.m` 或真实 `@interface`，它是源码头，不按聚合头硬搬，必须先解决命名冲突和公开头设计，避免同名 public header 互相覆盖。
- `Core` 只能有一层真实目录，禁止磁盘上出现 `Pod名@Pods/Core/Core/...`，也不要用 podspec 虚拟 subspec 再包一层 `Core/**/*`。移动目录后同步检查 podspec 递归通配、公开头边界、README 目录结构和 `pod install` 后的 Development Pods 展示。

#### 1.2.1、<span id="switch-case-comments">`switch` / `case` 分支注释</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- OC 新项目和 OC 老项目中 Jobs 自己维护的新增、修改和存量回归代码，只要使用 `switch`，每个 `case` 的分支说明都必须使用独立一行的 `///`，放在该标签紧邻上方并与 `case` 保持同缩进；禁止写成 `case ...: // ...` 或把分支说明接在单行执行语句末尾。枚举定义处已有注释不能替代 `switch` 使用处的独立分支注释。
- 已有的行尾分支说明应保留原语义并上移为 `///`；编译器、lint 或格式化工具控制注释不当作分支说明，必要时保留原位并另补 `///`。多个枚举值合并在同一个 `case` 时写一条覆盖全部值的独立注释；连续的多个 `case` 标签每个分别写。`default` 同样使用独立 `///` 说明兜底或未知值处理语义。

  ```objc
  switch (displayMode) {
      /// 处理多行尾部截断模式
      case JobsLabelTextDisplayModeMultiLineTailTruncation:
          break;
      /// 未匹配已知分支时执行兜底处理
      default:
          break;
  }
  ```

#### 1.2.2、<span id="xcode-git-placeholder">工程占位文件</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `.gitkeep` 仅用于 Git 空目录占位，不得显示在 Xcode 导航中，不得成为文件引用、target 成员或进入任何构建、资源复制及打包阶段；文件同步组也须检查实际展示与自动成员。非空目录中的冗余占位可在确认后清除，仍需保留的空目录不得为隐藏文件而丢失；不得修改第三方或生成工程来处理自有工程占位。完成后核对工程引用、构建资源清单和 App 包，不能把“未显式引用”当成已经排除。

### 1.3、<span id="core-support-boundaries">`Core` / `Support` 文件夹职责</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `Core` 承载准备对外暴露的核心能力；`Core` 代码头文件通常进入 `public_header_files`，代表使用方能看到的 API 边界。
- `Resource` 和 `Core` 平级，专门承载非代码资源；图片、`*.bundle`、声音文件、`*.json`、`*.plist`、`*.xcprivacy`、`.xcassets`、字体、音视频等都放入真实 `Resource` 目录，不塞进 `Core`，也不只在 podspec 中虚拟分组。
- `Support` 辅助 `Core`，放实现细节、兼容代码、内部分类、桥接文件、局部宏和非公开工具。`Core` 如果必须引用 `Support`，只允许写在 `*.m` / `*.mm` 内，并使用 `<Pod名/Support头文件.h>` 这类尖括号形式。
- 某个 Pod 缺文件时，最合理路径不是立刻新增跨 Pod 引用，而是去源头 `JobsByOCPods` 寻找，迁移到当前 Pod 的 `Support` 文件夹下，并按既定目录格式放入。
- 能放进当前 Pod `Support` 解决的，不要轻易加新的 Pod 依赖。只有该能力确实属于独立公共能力、多个 Pod 都应该复用时，才考虑拆成独立 Pod 或依赖已有 Pod。
- `Core` / `Support` 的真实磁盘目录结构必须能在 [**Xcode**](https://developer.apple.com/xcode) / Pods 工程里显示出来。新增、删除、移动目录后，通过 `JobsPodspecKit.rb` 动态映射，`pod install` 后应反映真实目录结构。

### 1.4、<span id="header-boundaries">头文件引用边界</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `Core` 引用 `Core`、`Support` 引用 `Support` 时，依赖可写在 `*.h`；`Core` 引用 `Support` 时写在 `*.m` / `*.mm`，避免把内部实现细节泄露到公开头文件。
- 系统头、第三方 Pod、内源 Pod 的公开依赖默认写入当前模块同名 `*.h`；Jobs 自己维护的 `*.m` / `*.mm` 顶部只保留自身同名头文件，以及当前 Pod 内部确需下沉到实现层的 `Support` 私有头。
- 用到其他 Pod 时，一律优先 `__has_include` 双通道保护性写法 + 聚合头，先尝试 `<Pod名/聚合头.h>`，再 fallback 到 `"聚合头.h"`；不要裸写第三方 / 其他 Pod 的内部子头，也不要把保护性 import 留在实现文件。
- 对 `JobsOCDSL`、`JobsMakes`、`JobsModelDSL`、`JobsBlock`、`JobsOCDefs` 这类聚合头，按“必须上提到同名 `*.h`”执行；如果上提后暴露循环依赖，要通过前向声明、依赖下沉、拆 Support 或修 podspec 边界解决，不退回实现文件。
- 头文件只引入当前 `*.h` 真实暴露类型、协议、宏或声明所需要的最小模块；普通实现细节头可留在 `*.m`，但 `__has_include` 保护性 import 和上述 Jobs 聚合头不适用该例外。
- 如果某个 Pod 已经提供聚合头，外部引用必须引入聚合头，不要因为当前只用到其中一个协议、宏、分类或类，就绕开聚合头单独引入内部子头。聚合头是这个 Pod 对外承诺的头文件边界，子头只是聚合头内部组织细节。
- 禁止用“补一个更具体的子头 import”来掩盖 podspec 依赖、公开头暴露、modulemap、`HEADER_SEARCH_PATHS` 或循环依赖问题。例如已经引入 `JobsOCProtocols/JobsBaseProtocolHeader.h` 时，不要再为了 `BaseProtocol` 单独引入 `JobsOCProtocols/BaseProtocol.h`；如果 `BaseProtocol` 仍未声明，应排查 `JobsOCProtocols` 的直接依赖、聚合头导出、Pod 生成物和模块边界。
- 只要某个文件用了 `MacroDef_Cor.h` 里提供的颜色相关能力，例如 `JobsWhiteColor`、`JobsClearColor`、`HEXCOLOR(...)`、`UIColor.xy_*` 等，则该文件的 `*.h` 头文件必须显式补上 `XYColorOC` 的双通道保护性导入；不要只依赖 `*.m`、PCH、别的聚合头或间接包含。

  ```objc
  #if __has_include(<XYColorOC/XYColorOC.h>)
  #import <XYColorOC/XYColorOC.h>
  #else
  #import "XYColorOC.h"
  #endif
  ```

- 这条规则优先作用在公开头文件边界：如果 `MacroDef_Cor.h` 的颜色宏或 `XYColorOC` 能力是在 `*.h` 里被声明、默认值、宏定义、内联函数或点语法签名直接用到，就必须把上面的导入写进对应 `*.h`；只有确定相关能力纯属 `*.m` 内部实现细节时，才允许只在 `*.m` 导入。

  ```objc
  #if __has_include(<JobsOCDefs/JobsDefines.h>)
  #import <JobsOCDefs/JobsDefines.h>
  #else
  #import "JobsDefines.h"
  #endif
  ```

- 不要在公开头里写脆弱的相对路径，例如 `../../xxx.h`。如果必须靠搜索路径才能找到，要回到 podspec / `JobsPodspecKit.rb` / `header_mappings_dir` / 聚合头设计上修正。

### 1.5、<span id="pod-splitting">本地 Pod 拆分策略</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 拆 Pod 前先确认职责边界：这个能力是公共基础能力、业务 UI、工具分类、模型、宏定义、资源包，还是某个 Pod 的内部辅助实现。职责没分清，不要急着建新 Pod。
- 从 `JobsByOCPods` 分离能力时，优先保持原始文件命名、注释风格和调用方式，先完成边界收口，再考虑小范围整理。
- 新 Pod 目录必须使用 `Pod名@Pods`，内部至少包含 `Core`、`Pod名.podspec`、必要时包含 `Support`、`JobsPodspecKit.rb`、`README.md`、入口头 `Pod名.h`。
- 能用 `Support` 消化的跨域访问问题，优先迁移到当前 Pod `Support`；确实属于可复用公共能力时，才新增 Pod 依赖。
- 对第三方库做 Jobs 风格补充时，优先独立成本地管理的 `Extra` Pod，并以 `Extra` 结尾，例如 `BRPickerViewExtra`、`GKCustomNavigationBarExtra`、`HTMLDocumentExtra`。这些补充不直接改外援源码，优先放入对应 `Extra@Pods/Core`。
- `Extra` Pod 里如果发现继承自 `NSObject`、实质承担配置 / model 职责的第三方类或本地适配类，默认做成 `类名+DSL.h/.m` 的形式并入对应 `Extra` Pod 的 `Core`。每组文件都必须用各自名字命名的文件夹包裹管理，例如 `Core/BRPickerStyle/BRPickerStyle+DSL/BRPickerStyle+DSL.h`；即使该目录下只有 `BRPickerStyle+DSL.h/.m` 这一组，也不允许直接平铺在 `Core/BRPickerStyle/` 下。
- 一个文件只办一件事。遇到历史代码在 `类名+Category.h/.m` 里顺手定义主类、兼容空类、记录类、配置类等独立类型时，必须拆到独立的 `类名.h/.m` 文件；category 文件只保留 category 职责。为防止旧代码或外部库重复定义，兼容类声明和空实现默认用 `#ifndef` 宏保护。
- 批量修改后，如果用户指出一个具体文件的问题，默认按同一套批量规则做全局回归扫描。只要该问题可能由统一脚本、统一替换、统一 import 规则造成，就不能只修被点名文件，要在同一覆盖范围内找同类问题并同步修正。
- 但凡修改本地 Pod，不管是新增、删除、重命名、调整 `Core` / `Support`、公开 API、入口头、资源、podspec、`Podfile.deps` 还是依赖关系，都必须扫描整个归属工程里使用到这个 Pod 的代码并同步更新。扫描范围至少包括主工程源码、Demo 入口、`#import` / 聚合头引用、其它 Pod 的 podspec 依赖、`Podfile` / `Podfile.deps`、README / 技术文档和脚本中的 Pod 名；不能只改 `Pod名@Pods` 目录。`Pods/`、`Podfile.lock`、`PodspecDependencyReport` 等生成物如果本轮没有执行生成流程，不手工硬改，但最终必须明确标出仍需刷新。
- 变更 OC 版 `JobsByPods` 的 Jobs 自建 Pod，或在 OC 老工程变更该 Pod 的对应能力时，必须在同一任务执行[共享依赖变更与 JobsProds 同步](./项目路径与同步映射.md#jobsprods-shared-dependencies)，同步所有实际消费方。
- 每次新增、删除或调整 Pod 依赖，都要同步检查直接依赖和第二层以下间接依赖。不要只看当前 podspec 里写了什么，还要看它依赖的 Pod 又依赖了谁。
- 严禁用“互相依赖”解决编译问题。出现循环依赖时，要把公共部分下沉到更底层 Pod，或把内部实现移动到 `Support`，而不是继续堆 `dependency`。
- 调整本地管理的子 Pod、`Podfile`、`Podfile.deps`、`JobsPodspecKit.rb` 或 `post_install` / `post_integrate` 逻辑后，不能只以 `pod install` 不报错作为完成标准。必须额外确认 `Pods/Pods.xcodeproj` 能被 `xcodeproj` 正常打开、`PBXProject` 根对象没有被新文件引用覆盖、`xcodebuild -workspace ... -list` 能列出目标 Pod scheme，并且 Xcode 左侧 `Development Pods > Pod名` 能展开到 `Core` / `Support` / `Pod` / `Support Files` 等真实子项。
- 如果 Xcode 左侧能看到 Pod 名但点击后没有子项，优先怀疑 Pods 工程文件被脚本写坏或 UUID 冲突，而不是怀疑 CocoaPods 没装成功。重点检查 `Podfile` 里手动给 `Pods.xcodeproj` 增加文件引用、移动 group、固定 UUID、补 `Podfile.deps` / 报告文件引用等逻辑；这类增强只能做展示辅助，失败或冲突时应跳过，不能破坏 CocoaPods 生成的 `PBXProject`、root group 和 Development Pods 树。
- 本地子 Pod 的可用性回归至少覆盖三步：`pod install --no-repo-update`、`ruby -rxcodeproj -e 'p = Xcodeproj::Project.open("Pods/Pods.xcodeproj"); puts [p.root_object.isa, p.targets.map(&:name).grep(/Pod名/)].inspect'`、`xcodebuild -workspace 工程.xcworkspace -scheme Pod名 -configuration Debug -sdk iphonesimulator -destination 'generic/platform=iOS Simulator' build`。如果改动会影响主 App Demo，还要编译主 App scheme。

#### 1.5.1、<span id="property-macros">`JobsDefineProperty.h` 属性宏覆盖</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `JobsOCDefs` 是最底层定义 Pod，`JobsDefineProperty.h` 里对系统冗长的 `@property` 做了 `Prop()` / `Prop_strong()` / `Prop_weak()` / `Prop_assign()` / `Prop_copy()` / `Prop_retain()` 简短定义。Jobs 自己维护的代码默认使用这些宏，不再新增系统冗长写法。
- 全局覆盖范围：项目主工程、非 `Pods` 文件夹及其下辖文件、`JobsByPods` 中除 `ManualByOCPods@Pods` 之外的本地管理 Pod。外援 Pod、`Pods/` 生成物、`JobsByPods/ManualByOCPods@Pods/` 下手动托管的第三方源码不做覆盖。用户明确指定旧工程“除了 `Pods` 文件夹下”时，按该工程实际外援边界执行。
- 限定范围内只要出现真实 `@property` 声明，就要替换为属性宏；不只处理 `strong` / `weak` / `assign` / `copy` / `retain`，`readonly`、`readwrite`、`class`、`getter=`、`nullable`、`nonnull` 等属性参数也要并入对应宏参数。属性之间如果没有注释，不保留空行。
- 执行覆盖后要确认使用 `Prop_*()` 的目标头文件直接导入属性宏头，不依赖 `.m`、PCH 或间接包含。新本地 Pod 优先按真实模块导入 `JobsDefineProperty.h` / `JobsOCDefs` 聚合入口；旧主工程如果实际宏头叫 `DefineProperty.h`，就必须写 `#import "DefineProperty.h"`，不要误写成 `JobsDefineProperty.h`。
- 如果某个独立 Pod 因宏不可见编译失败，优先补该 Pod 对 `JobsOCDefs` 的直接依赖和保护性 import，而不是退回系统 `@property` 写法。

### 1.6、<span id="pod-readme-sync">Pod README 同步规则</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每个本地 Pod 都应有自己的 `README.md`，因为每个 Pod 本质上都是相对独立的工程。
- 只要更新 Pod 的 `Core`、`Support`、podspec、依赖、资源、入口头、公开 API，就要同步更新该 Pod 的 `README.md`。
- Pod README 至少说明：用途、适用场景、目录结构、`Core` / `Support` / `Resource` 边界、公开能力、内部辅助能力、依赖关系、引用方式、资源说明、验证方式、风险说明。
- README 不要只写口号。它要能帮助后续排查：这个 Pod 为什么存在、哪些文件是公开的、哪些文件只是内部支撑、缺文件时应该回哪里找、修改依赖后要看哪个报告。

#### 1.6.1、<span id="api-snippets-sync">OC 双工程文档与公共 CodeSnippets 强制同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 调整 OC 工程能力、底层自建 API、工程文档或公共 CodeSnippets 时，必须先读取 [文档与公共代码块位置](./项目路径与同步映射.md#oc-sync-paths)，按实际新老工程定位同步对象，再执行下列强制同步。
- 每次调整任一 OC 工程中的 Jobs 自维护能力，不论改动位于主工程还是本地 Pod，也不论是新增、删除、重命名、公开 API、固定写法、Demo、资源、依赖或行为变化，都必须同步检查并更新两份根 `README.md` 和相关 `.codesnippet`；不能只更新实际落码的一侧。
- 但凡新增、删除、重命名或改变 `JobsOCDefs`、`JobsBlock`、`JobsMakes`、`JobsOCDSL`、`JobsModelDSL`、公共协议、宏、基础组件公开入口等底层自建 API，同一任务必须同步核对 OC 新老工程对应实现、公开头、相关 Pod / 根 README、宿主 Demo、两份框架文档和公共 CodeSnippets；某项没有对应内容时也必须完成检索，并在交付中明确说明无需修改。
- 两份根 README 的特色说明、能力矩阵、Demo 代码和使用边界必须保持同步。唯一允许的固定差异是工程形态：本地 Pod 工程只说明“相关功能由本地 Pod 管理”，主工程集成工程只说明“相关功能集成于主工程管理”。
- 每份 README 只陈述当前工程自身的管理形态，不提及、比较或引导读者查看另一份工程。同步校验时先把工程形态说明归一化，再比较对应章节，归一化后的内容必须一致。
- README 和 CodeSnippets 都不是 API 权威源。更新前必须以 Jobs 自维护源码、公开头和可运行 Demo 核对真实签名；若能力尚未在某一工程落地，不得先写成已支持，应先完成对齐或明确记录当前缺口。
- 代码块至少使用 `plutil -lint` 校验；涉及固定 API 或完整用法时，优先采用“全暴露写法”，让 README 的精炼 Demo 与代码块的可直接复用版本相互对应。

### 1.7、<span id="dependency-reports">依赖报告与循环引用校正</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Pod 之间的上下依赖关系，会在每次 `pod install` 时通过脚本挂载加载；涉及挂载、依赖报告或循环依赖排查时，必须先读取 [依赖报告脚本入口](./项目路径与同步映射.md#dependency-report-entry)定位真实文件。

- 依赖报告生成物位于：

  ```text
  PodspecDependencyReport
  ```

- 修改或增删本地管理的子 Pod 依赖后，必须查看 `PodspecDependencyReport`，校正上下依赖关系，重点排查循环引用。
- 不能只看第一层依赖。有些风险藏在第二层、第三层或聚合 Pod 之后，需要沿报告仔细甄别。
- 能生成 `PodspecDependencyReport`，说明对应时间点 `pod install` 已执行成功，依赖关系至少在当时是正常的。后续排查“什么时候还正常”时，可以把报告生成时间作为关键节点。
- 如果依赖报告显示链路过长或边界混乱，优先通过下沉公共能力、迁移内部文件到 `Support`、减少公开头引用来修正，而不是继续扩大 `HEADER_SEARCH_PATHS`。

### 1.8、<span id="pod-scripts">`ScriptsByPods` 脚本约定</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `ScriptsByPods` 存放适用于整个当前工程的脚本，其中一部分会挂载到 `pod install` 后自动运行。
- 因为 [**CocoaPods**](https://cocoapods.org/) 本身使用 [**Ruby**](https://www.ruby-lang.org) 生态，Pod 相关脚本优先使用原生 Shell + Ruby。除非确实没法低成本实现，不要引入 [**Python**](https://www.python.org)、[**Node.js**](https://nodejs.org) 或其他额外运行环境。
- 能在 Shell 里稳定完成的路径处理、文件扫描、日志输出、交互确认，不要强行换语言。能在 Ruby 里直接读 podspec / Podfile / CocoaPods 上下文的，不要绕远路。
- 脚本仍然遵守本文 `二、MacOS Shell 脚本` 的基座规则：`# shell: zsh`、路径变量、彩色日志、README 阻塞、防误触、`main "$@"`、危险操作 `YES` 确认、静态检查。
- OC 项目的 `Podfile.deps` 只维护 `pod` 依赖定义，不直接执行外部脚本；外部脚本统一由 `Podfile` 调用，并且必须具备“脚本不存在就跳过、不影响 `pod install` 主流程”的保护。
- OC 新旧工程及 JobsProds 的 `Podfile` / `Podfile.deps` 依赖排版执行[依赖选项列对齐](../jobs-podspec/SKILL.md#podfile-option-alignment)。
- OC 新旧及 JobsProds 的 iOS 工程遵循 [Pod 依赖版本策略](../jobs-podspec/SKILL.md#pod-version-policy)。仍调用旧 Objective-C Lottie API 的工程按实际兼容边界保留必要版本约束。
- 采用或调整 `Podfile` / `Podfile.deps` 解耦时，必须加载 [jobs-podspec 的解耦、展示与脚本边界](../jobs-podspec/SKILL.md) 1.6.1 节，执行逐条依赖声明、Xcode 红钻引用态与工程完整性的共同验收。
- `Podfile` 中所有 `ScriptsByPods`、`.command`、`.sh`、`.rb` 脚本调用，以及 `load` 外部 Ruby 文件，都按可选增强处理：脚本缺失、`chmod +x` 失败、脚本执行失败时只打印告警并返回，不用 `raise` 中断。除非用户明确指定强制门禁，否则依赖报告、[**CodeGraph**](https://github.com/colbymchenry/codegraph) 等 post-install 脚本都不能阻塞主流程。

### 1.9、<span id="readable-layout">可读性优先的提行与缩进</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- OC 函数、方法、条件分支、循环、Block、懒加载和配置代码逐层缩进。每个动作、每条布局约束和每个变量声明各占一行，不把完整实现压成一行。Block 的参数放在开头，正文从下一行开始，嵌套分支和无参数 Block 同样展开。
- 同一作用域内，`return` 紧跟完整代码块结束的 `}` 时，把 `return` 提到该行末尾，写成 `};return 表达式;` 或 `};return;`。使用一个英文分号，`}`、`;`、`return` 之间不留空格。已有分号就复用。没有紧跟 `}` 的 `return` 仍独占一行。遇到行尾注释、两者之间的注释或预处理指令时保留分行，不跨语法边界拼接。

  ```objc
  static NSData *encode(NSDictionary *request) {
      if (![NSJSONSerialization isValidJSONObject:request]) {
          return nil;
      };return [NSJSONSerialization dataWithJSONObject:request options:0 error:nil];
  }
  ```

- `init` / `initWith…` 中，给 `self` 赋父类初始化结果后立即判断 `self` 时，合写为 `if (self = [super init]) {`，不把赋值单列一行。带参数的父类初始化保留原 selector 和实参。初始化成功后才设置实例变量，最后在分支外写 `};return self;`。
- `@implementation` 的完整声明与首段实际代码之间隔一行。没有注释就留一个空行。有说明时，备注或注释不算实际代码，直接放在声明和首段代码之间，前后都不额外插空行。末段实际代码与 `@end` 之间留一个空行。

  ```objc
  @implementation JMDBConnection
  // 您好
  - (instancetype)initWithHandle:(NSString *)handle {
      if (self = [super init]) {
          _handle = handle.copy;
          _released = dispatch_group_create();
          dispatch_group_enter(_released);
      };return self;
  }

  @end
  ```

- `@interface` 的完整声明与内容区之间、内容区与 `@end` 之间各留一个空行。`@end` 与后续声明或实现之间也留一个空行。以上规则适用于 `*.h` / `*.m` / `*.mm` 中的类、Category 和匿名扩展。跨行声明和 ivar 区保持完整，不在宏续行、注释、字符串和生成区机械插行。

  ```objc
  @interface AFSecurityPolicy (Extra)

  +(JobsRetAFSecurityPolicyByAFSSLPinningModeBlock _Nonnull)initBy;
  +(AFSecurityPolicy *_Nonnull)initByModeNone;
  +(AFSecurityPolicy *_Nonnull)initByModePublicKey;
  +(AFSecurityPolicy *_Nonnull)initByModeCertificate;

  @end

  @implementation AFSecurityPolicy (Extra)

  +(JobsRetAFSecurityPolicyByAFSSLPinningModeBlock _Nonnull)initBy{
      return ^AFSecurityPolicy *_Nonnull(AFSSLPinningMode data){
          return [AFSecurityPolicy policyWithPinningMode:data];
      };
  }

  +(AFSecurityPolicy *_Nonnull)initByModeNone{
      return [AFSecurityPolicy policyWithPinningMode:AFSSLPinningModeNone];
  }

  +(AFSecurityPolicy *_Nonnull)initByModePublicKey{
      return [AFSecurityPolicy policyWithPinningMode:AFSSLPinningModePublicKey];
  }

  +(AFSecurityPolicy *_Nonnull)initByModeCertificate{
      return [AFSecurityPolicy policyWithPinningMode:AFSSLPinningModeCertificate];
  }

  @end
  ```

- DSL 仍保持同一对象的一条链，每个配置动作单独一行。纯表达式或长参数按可读性分行，不改变求值顺序、捕获策略、返回类型、异常与生命周期行为。

  ```objc
  return ^__kindof NSMutableParagraphStyle *(CGFloat value) {
      @jobs_strongify(self)
      if (@available(iOS 7.0, *)) {
          self.defaultTabInterval = value;
      };return self;
  };
  ```

- 用户指出紧凑写法时，在当前工程的 Jobs 自维护 OC 代码中排查并修正同类问题，同步修正相关示例和 CodeSnippets。检查 `}return`、块后另起一行的 `return`、拆开的初始化赋值与判断、同一行多个动作、单行函数或 Block、同一行多个 DSL 配置。保留符合上文的 `};return`，人工排除字符串、注释及合法语法。排除外援、生成代码和未点名的来源工程，执行语法检查和必要构建。
- 纯格式刷新只改空白、换行和缩进，不改 selector、类型、宏、Block、调用顺序或实现。修改前以当前磁盘内容留基线，修改后核对非空白 token、字面量、注释和预处理续行不变，并执行 `git diff --check`。补 `};return` 的分号或将初始化赋值移入 `if` 涉及 token 变化，须单独核对差异并做语法检查，确认父类初始化只调用一次，返回路径与执行顺序不变。适用于 OC 新旧主工程及 Jobs 自建 `JobsByPods/`。外援 Pod、供应商、生成代码和所有权不明源码继续按 1.1 排除，不因示例使用第三方类名而修改其上游源码。

### 1.10、<span id="dsl-principles">Jobs DSL 总体思想</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Jobs 的 OC / Swift DSL 本质是一套命名和调用思想：用点语法 + 链式语法让对象从创建、配置到调用尽量一路设置下去，减少散落赋值和割裂的中间变量。
- `JobsMakes`、`JobsOCDSL`、`JobsModelDSL` 及相关自建 Pod 里的当前实现是 OC Jobs API 的唯一权威源；公共 CodeSnippets 只是辅助使用记录，不能反过来定义 API。写代码前先核对封装实现，再参考代码块；两者冲突时以最新封装为准，并反哺修正代码块。
- Jobs 自维护的上层 OC 代码不直接调用已纳入 Jobs 封装体系的系统 API：创建走 `JobsMake`，属性/方法走 `JobsOCDSL` / `JobsModelDSL`，Block 走 `JobsBlock`。发现系统 API 还没有对应封装时，先在正确的自建 Pod / 类型层补齐封装，再回到调用方落地，不把裸调用当成长期兼容方案。
- Jobs 自维护调用方创建任何 [**Apple**](https://www.apple.com/) 系统类时都必须先进入 Jobs 创建 DSL，不以“这个类型还没有封装”为由保留 `Type.new`、`[Type new]`、`Type.alloc.init` 或 `[[Type alloc] init...]`。无入参构造复用或补齐 `jobsMakeType(^(Type *object) { ... })` 一类“创建对象 + 配置 Block”入口；裸 `new` / `alloc-init` 只允许存在于该入口的底层实现。
- 带初始化参数的系统类不把构造参数硬塞进通用 `jobsMakeType`。必须在真实系统类型的 Jobs 分类上提供类级 Block 初始化 DSL，按既有 `initByXxx` 语义命名，例如 `+(JobsRetNSUserActivityByNSStringBlock)initByActivityType`，调用方写 `NSUserActivity.initByActivityType(activityType)`；`[NSUserActivity.alloc initWithActivityType:activityType]` 只允许留在该类级 DSL 的实现内部。初始化完成后直接继续实例 `byXxx(...)` 链，不能再以局部变量重复起链。
- 系统类实例创建后，当前类型自己声明的属性、0 入参实例方法和 1 入参实例方法全部使用 `JobsOCDSL`：属性写入使用 `byProperty(value)`，无入参方法使用 `byAction()`，单入参方法使用 `byAction(value)`。除查询或明确终止动作外，Block 必须返回当前具体类型以维持一镜到底；缺入口时先补真实所有者 DSL 和 `JobsBlock` typedef，再改调用方。
- 构造审计覆盖 OC 新工程 Jobs 自建 Pods 与应用层、OC 老工程 Jobs 自维护主工程和全部 Demo；排除 `Pods/`、`ManualByOCPods@Pods/`、`PodsManual/`、生成代码、第三方和所有权不明源码。`[super init...]` / `[self init...]`、初始化方法实现本身、系统固定生命周期、系统回调已经交付的实例，以及 Jobs 创建 DSL / 工厂的底层实现属于明确边界，不得机械替换。
- 全量构造审计运行 `scripts/audit_oc_system_class_construction.rb --sdk-root "$(xcrun --sdk iphonesimulator --show-sdk-path)" <OC 新 Pods 与应用根...> <OC 老工程根...>`；输出的 `zero-argument` 必须进入 `jobsMakeType(config Block)`，`parameterized` 必须进入真实类型 `initByXxx(arguments)`。`factory_hits` 只统计工厂底层允许保留的原生构造，不能拿它抵消调用方 `issues`；最终要求调用方 `issues=0`。
- 对已经能看到 `JobsMakes` 且已有明确类型工厂的无参构造，可先运行 `scripts/migrate_oc_zero_argument_system_construction.rb <源码根...>` 干跑，再加 `--apply`；脚本只迁移白名单类型，不猜测带参初始化器，也不跨 Pod 自动补依赖。应用后必须二次干跑到 `replacements=0`，再由编译器核对 Block 参数类型和公开头可见性；能把后续配置并入创建 Block 时，继续人工收成同一 Block 内的一条 `byXxx` 链。
- 上述限制作用于调用方；`JobsMakes` / `JobsOCDSL` / `JobsModelDSL` 等封装的底层实现为了承接系统管线可以调用系统 API，但不得从实现层反向复制裸调用到业务层。每次新写或修改 OC 代码后，都要按同一映射反扫整个 OC 自维护范围，不只修被点名文件。
- Jobs 二次封装 API 不得因底层 Apple API 过期就机械复制 `API_DEPRECATED` / `API_DEPRECATED_WITH_REPLACEMENT` 到自己的公开声明，不得让上层调用 Jobs API 仍出现系统 deprecated 警告。在封装实现内用 `@available` 选择新 API 与旧系统回退；确实无法避免的旧 API 警告只能在最小实现语句上用 `SuppressWdeprecatedDeclarationsWarning(...)` 收口，不向调用方外溢。
- 调用方不得围绕同一个 Jobs 封装再补 `@available` 分支、重复调新旧 API 或自行压警告；发现这类补丁时，先修正 Pod / 旧工程对应封装，再删掉上层兼容分支，并在 OC 新工程、OC 老工程与 Swift 对应封装中做同语义回归。
- 只有 Jobs 公开 API 自身已无法维持语义、决定废弃，且已提供可用的 Jobs 替代入口时，才能对外标记 deprecated；message 必须指向 Jobs 替代 API，不能只复制 Apple 的底层提示。
- Jobs DSL 的第一性是对系统 API 的二次封装。OC / Swift 两侧允许因语言、Block / closure、范型、可选值、返回类型等差异采用不同实现形态，但判断是否应该补 DSL 时，永远先看对应系统 API 是否属于当前类型的覆盖范围，而不是先看另一侧代码是否已经存在同形态实现。
- DSL 命名统一使用 `by` + 首字母大写的属性名、单参数方法名或一个参数语义名。
- 遇到 `BOOL` 属性且系统名以 `is` 开头时，DSL 名省略 `is`，例如 `isSelected` 写成 `bySelected(...)`，`isEnabled` 写成 `byEnabled(...)`，保持 Swift / OC 两侧命名平行。
- DSL 覆盖范围不只限于 Apple 原生 API。Jobs 自建 Model、配置对象、业务基础对象也要按同一套思路封装；OC 侧重点体现在 `JobsModel` 的 `JobsModelDSL`。
- 对系统 API 进行二次封装成 JobsOCDSL 时，覆盖标准是当前类型自己声明的全部属性、0 个入参数方法、1 个入参数方法。父类已有能力放在父类 DSL，不在子类重复铺开；有返回值的方法默认也要收口为可继续链下去的主对象，除非该能力天然是查询或明确的终止动作。
- OC 因为 Block 类型繁多，所有可复用 Block typedef 必须集中放入 `JobsBlock` 管理；新增 DSL 前先查 `JobsBlock` 是否已有可复用类型，缺失再补到合适的 `JobsBlock.h`、`ReturnByCertainParametersBlock.h` 或其它既有分类头里，不在 DSL 头文件里私自散落 typedef。
- OC 项目里系统 API DSL 产生的相关 Block 定义全部收进 `JobsBlock`：按返回值和入参签名复用或补齐 typedef，DSL 头文件只引用既有 Block 类型，不本地声明临时 Block。
- `JobsBlock` 是全局 Block 服务，不只服务 DSL。整理 `JobsBlock` / `ReturnByCertainParametersBlock.h` 时，优先按返回值相同归为一组，同组第一行用 `/// 返回类型` 标注；`#pragma mark ——` 只写大类名，不写 `DSL` 字样。遇到外源 Pod 的 Block 定义，大类名写 Pod 名，例如 `#pragma mark —— ReactiveObjC`，再用 `/// RACSignal`、`/// RACDisposable` 这类返回值标注细分。
- 判断 Block 是否重复时，只看返回类型和入参类型；如果两个 typedef 的返回类型和入参类型完全一致，只是 Block 名不同，它们就是同一个 Block。新增调用优先复用现有 typedef；历史兼容名需要保留时，用 `typedef 已有Block名 兼容Block名;` 做别名，不再重复写一遍 `(^BlockName)(...)` 签名。
- `JobsBlock` 里的 Block 类型命名一律把 `Return` 缩写成 `Ret`，例如 `JobsReturnIDByAppLanguageBlock` 必须改成 `JobsRetIDByAppLanguageBlock`。修改 typedef 名后必须全局搜索并同步替换所有调用、属性、方法签名和文档引用；不要只改 `JobsBlock.h`。
- 默认不要新定义 Block。确实缺失时，先全局查 `JobsBlock` 现有类型和别名，确认没有同签名可复用项后，再补到对应返回值分组下，并同步检查公开头 import、podspec 依赖和 README。
- 新增 OC DSL 时要同时考虑公开头、podspec 依赖、README 和调用方 import 边界；`JobsOCDSL` / `JobsModelDSL` 负责链式分类，`JobsBlock` 负责 Block 类型，`JobsMake` 负责创建入口，职责不能混写。
- OC 链式 DSL 的 Block 必须返回可继续链下去的对象；除明确的终止动作外，不写只执行副作用却返回 `void` 的 DSL。Block typedef 优先返回 `__kindof 当前类 * _Nullable` 或主对象类型，方法实现里设置完属性后必须 `return self;`，否则点语法链会在这一节断掉。
- OC / Swift 两侧面对同一个 Apple API 或同一个 Jobs 自建模型语义时，应尽量保持 DSL 名称、参数语义、调用顺序平行；发现一侧缺失时，优先补齐缺失侧，而不是在业务代码里回退到裸赋值。
- “一镜到底”（亦称“一链到底”）覆盖 OC 应用侧所有支持 Jobs 点语法 / 链式语法的对象，包括 Model、配置对象、请求对象和业务基础对象。在同一个 `jobsMakeXxx`、懒加载 getter、配置闭包或连续配置语义中，主对象变量名只能作为整条链的起点出现一次；后续必须继续 `.byXxx(...)`、`.jobsXxx(...)` 或其它返回当前对象的点语法，不得再出现第二段 `object.byXxx(...)`、`object.method(...)`、`object.property = ...`。
- 子对象配置不能用 `object.child.xxx` 另起一条链。优先提供并使用 `byXxxBlock(...)` 这类回调 DSL：主链进入子对象配置 Block，子对象在 Block 内同样只出现一次，Block 结束后返回主对象继续原链。若现有 DSL 返回 `void`、降级为父类或无法从子对象回到主链，先在属性真实归属层补齐“返回当前具体对象”的 DSL 或父子对象 Block DSL，再改应用侧；不得以“API 暂时不够”为由保留多段接收者。
- 真正的查询取值、控制流分支、系统 / 第三方回调中无法形成同一主对象链的参数，以及明确的终止动作可以独立表达；终止动作必须放在链尾。连续存在多个返回 `void` 的终止动作时，每个动作分别以真实接收者起句，例如两个 `JobsNotificationCenter.Remove(...)`，不得因视觉上想“一链到底”而把第二个动作接到第一个 `void` 返回值上。外部构建器遵循其原生语义。除此之外，不以视觉分组、空行、注释或对象类型不同为由拆成第二个接收者。
- 全量回归时运行 `scripts/audit_oc_application_chains.rb <应用层源码目录...>`，先定位同一配置 Block 中重复起链的参数。同一 Block 参数在同一层级连续出现的、无嵌套代码块的 DSL，可先用 `scripts/collapse_oc_block_parameter_chains.rb --apply <源码目录...>` 收成一条链；但脚本只能证明语句相邻和括号平衡，不能证明 Objective-C 静态返回类型。应用前必须核对链上每个 selector 的真实返回值：子类专属 DSL 在前，会降级到父类的通用 DSL 在后；`byAdd`、`actionRetIDByGestureRecognizerBlock`、`actionObjBlock` 等返回 `void` / 固定宽类型的终止点以精确 selector 豁免，不得继续接链。禁止跨分支、嵌套 Block、异步回调或 `@jobs_weakify` / `@jobs_strongify` 生命周期边界拼链；应用后必须立即编译对应 target，以编译器暴露类型降级。收口后重跑审计并结合上述豁免逐项判断。扫描必须覆盖 OC 新工程和 OC 老工程的 Jobs 自维护应用层，排除 `Pods/`、`ManualByOCPods@Pods/`、`PodsManual/`、生成代码和他人源码；命中一种对象后继续反扫其它对象类型，不能只修用户举例的控件。
- 链条必须按静态类型从具体到通用排序。父类共有属性放在父类 DSL，子类专属能力放在子类 DSL。返回父类的调用只能放在链尾，或继续调用该父类可见的 DSL。需保留子类能力时，在真实所有者补返回当前具体类型的入口。
- 编译出现子类能力在父类返回值上不可见时，把子类 DSL 前移至第一个类型降级点之前，并排查查询和终止动作。不得通过强转、重复起链或回退裸系统 API 绕过。
- 返回 `CGRect` / `CGPoint` / `CGSize`、标量、查询对象、其它非主接收者或 `void` 的 Block DSL 都是终止动作，必须放在链尾，不能把后续对象 DSL 接在其返回值上。
- 写 DSL 示例、Xcode 代码片段和工程配置文档时，点语法以行为最小单位提行书写，方便按行删除或注释。跟在某一行 DSL 后面的解释统一用两根双斜杠 `//`；单独成行的段落说明统一用三根双斜杠 `///`。
- 写 Objective-C 代码、DSL 示例、懒加载 getter 前，先核对实际封装 API，再查看公共 CodeSnippets 中是否已有可复用的 Xcode 代码块；代码块未过时时，优先沿用其命名、占位符和链式组织方式。
- 如果本轮更新了 OC 侧封装、DSL、JobsMake、Block typedef 或固定写法，必须同步检查并反哺公共 CodeSnippets 里的相关 `.codesnippet`，让代码块示例跟真实 API 保持一致；不要让片段继续传播旧封装、旧命名或散落赋值写法。
- 公共 CodeSnippets 的 OC 片段默认采用“全暴露写法”：列全常用配置、操作和兼容分支，遵循 Jobs 封装与聚合头边界，供使用者按需求删减。
- 完善或纠错代码片段后按同一写法反扫 OC 新旧工程应用层，将 Jobs 自维护范围内已有 DSL 覆盖的裸赋值、裸调用收口。排除外援、供应商和生成代码。
- DSL 示例每个属性、状态、事件或操作各自独立成行。单参数入口优先；要表达非默认状态且确需额外参数时才使用多参数入口。

#### 1.10.1、<span id="functional-block-apis">0 / 1 入参功能方法统一 Block 化</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 把 OC 新工程 `JobsByPods/` 下 Jobs 自建 Pod 作为功能权威源，并同时覆盖 OC 新工程应用层 / 所有 Demo 页面、OC 老工程的主工程集成代码及其 Demo。范围包含公开与私有的 Jobs 功能方法，不能只改 Pod 或只改底层；继续排除 `Pods/`、`ManualByOCPods@Pods/`、`PodsManual/`、生成代码、第三方和所有权不明源码。
- Jobs 自定义功能方法只要原签名为 0 个或 1 个入参，就改为“无入参方法返回 Block”的形态：原 0 入参方法调用由 `[object action]` 改为 `object.action()`，原 1 入参方法调用由 `[object action:value]` 改为 `object.action(value)`。方法名保留原第一段 selector 名，声明、实现、协议、调用点、Demo、README、工程文档和 CodeSnippets 必须一次同步，不保留半套旧调用。普通 1 入参方法必须直接替换原声明和原实现，不得自动保留 `-(void)action:(id)value` + Runtime 转发薄包装；只有能用协议、SDK 头、Target-Action、selector 字符串或不可修改消费方证明的真实 ABI 契约才保留 trampoline。
- 任何“方法返回 Block”的声明与实现都必须在返回类型后显式标注 `_Nonnull`，不得只依赖 `NS_ASSUME_NONNULL_BEGIN`。真实可空的 Block 属性 getter 是例外：属性必须同步声明为 `nullable`，getter 保持 `_Nullable`，不得为过编译把可空属性伪装成非空功能方法。
- 这类改造只改变 API 表述，不改变功能内核：把原方法体完整迁入返回的 Block，Block 入参类型等于原方法入参类型，Block 返回类型等于原方法返回类型；原方法返回 `void` 时使用对应 `jobsByXxxBlock` 并视为终止动作，原方法返回当前对象时才继续返回当前对象，不得为了表面链式擅自改变查询值、错误值或业务返回值。
- 实例方法返回的 Block 默认在外层 `@jobs_weakify(self)`、Block 内 `@jobs_strongify(self)` 后执行原逻辑；原有提前 `return`、可用性分支、副作用顺序、默认值和异常边界保持不变。Block 内 `self == nil` 时的返回值必须与原来给 `nil` 接收者发消息的结果等价：对象返回 `nil`，标量 / 结构体返回零值，`void` 直接结束。类方法按真实捕获需求处理，不机械制造无意义的弱引用。
- 出现 `__weak typeof(self) weakSelf = self;` 和 `__strong typeof(weakSelf) self = weakSelf;` 时，统一改为 `@jobs_weakify(self)` / `@jobs_strongify(self)`。使用者必须通过下面的完整双通道引入 `JobsDefines.h`，不得只写单路 import。该引入只能放在对应 `.h` 的 import 区，`.m` / `.mm` 不得出现这段；无同名头时先定位真实对外头或为 Jobs 自建源补齐合法头，不得因为方便把宏头留在实现文件：

  ```objc
  #if __has_include(<JobsOCDefs/JobsDefines.h>)
  #import <JobsOCDefs/JobsDefines.h>
  #else
  #import "JobsDefines.h"
  #endif
  ```

- `JobsBlock` 自身是 `JobsOCDefs -> JobsBlock` 的底层依赖端，不得为使用宏反向 import `JobsOCDefs` 形成循环依赖；因此 `JobsBlock` 内部实现是唯一固定例外，可保留显式 `__weak` / `__strong`。其它 Jobs 自维护 Pod、应用层和 Demo 不得借用这个例外。
- 系统 / 框架 / 不可修改消费者必须按原 selector 调用的契约入口不得直接改签名，包括生命周期、父类覆写、协议 / delegate / dataSource 必选方法、属性 getter / setter、Target-Action、通知 selector、KVC / KVO、归档复制、Runtime / swizzle 入口以及仍在编译的第三方调用。语义安全时保留最小契约 trampoline，把原功能内核完整迁入不与属性 / 系统 selector 冲突的 Jobs Block 门面；0 参契约因无法同名重载，统一使用 `jobsXxx` 新名，1 参契约存在属性、协议或外部同名风险时也使用 `jobsXxx`。属性 getter、协议 getter 与跨模块公开 getter 必须在声明、实现和所有协议侧共同保留原返回类型，另设 `jobsXxx` Block 门面；严禁协议声明返回 Block、实现却仍返回对象或标量，否则编译可能成功但运行会把对象 / 标量当 Block 执行。`sharedManager` / `destroySingleton` 是跨协议、宏和第三方消费者的固定 ABI，原入口固定保留，Jobs 调用统一走 `jobsSharedManager()` / `jobsDestroySingleton()`；`AppToolsProtocol` 的 `getViewModel` / `getButtonModel` 存在不可修改实现，原 getter 固定保留，Jobs 自有实现另设 `jobsGetViewModel()` / `jobsGetButtonModel()` 门面，而按协议持有的通用接收者继续调用原 getter；已经以 `jobs` 开头却与旧分类冲突的入口使用可检索后缀（如 `jobsGetCurrentViewControllerBlock()`）承载 Block 门面。普通 Jobs 自有方法不得以“兼容”为由永久保留旧实现；迁移期薄包装必须在无外部契约后删除。
- 属性 setter 尤其不能把 `setFrame:`、`setSelected:`、`setState:`、`setViewModel:` 直接改成无冒号 Block 方法；否则 UIKit、KVC/KVO、点赋值和协议消费者仍发送原 selector，却绕过 Jobs 自定义内核。正确结构固定为原 `setXxx:` trampoline + `jobsSetXxx` Block 门面，Block 内调用父类 setter 时继续写 `[super setXxx:value]`，不得写 `super.setXxx(value)`。存量误迁移统一用 `scripts/restore_oc_fixed_property_setter_facades.rb` 按审核后的计划表恢复，并反扫重复的 `setXxx:` 实现与错误的 `@selector(setXxx)` 自转发。
- 固定 ABI trampoline 获取 Block 门面时必须非虚调用地绑定当前 `@implementation` 的具体实现：实例方法通过 `JobsBlockInstanceMethodIMP(ClassName.class, @selector(jobsXxx))` 取 IMP，类方法通过 `JobsBlockClassMethodIMP(ClassName.class, @selector(jobsXxx))` 取 IMP，再传入当前 `self` 同步获取 Block。两个 Runtime helper 统一定义在 `JobsBlockDef.h`，同时兼容 `NSObject` 与 `NSProxy` 根类体系；不得直接依赖 `instanceMethodForSelector:` / `methodForSelector:`。禁止在 trampoline 里写 `self.jobsXxx`；否则子类 Block 内的 `[super lifecycleMethod]` 进入父类 trampoline 后，会因动态派发重新回到子类 `jobsXxx`，形成生命周期递归、Block 重复 copy 和栈溢出。存量与新生成代码统一用 `scripts/ensure_oc_fixed_block_trampoline_dispatch.rb` 审计收口。
- 一参数方法 `foo:` 收成无冒号 Block getter `foo` 后，Block 内核如果仍需调用系统、框架或保留的固定 selector，必须写 `[self foo:value]`；严禁写 `self.foo(value)`，后者会重新取得当前 Block 并调用自身，形成无限递归和栈溢出。迁移后必须运行 `scripts/restore_oc_recursive_block_kernel_dispatch.rb --apply`，只按脚本中已核对的 Foundation / UIKit / 框架固定 selector 白名单收口；普通 Jobs 方法在 Block 内可能存在有终止条件的同步递归或切到主线程后的异步自调用，不能仅凭“当前 Block 方法名与点调用同名”改回冒号消息。零参数、顶层多参数和白名单外命中必须人工确认固定契约。
- Jobs 自建 Block getter 严禁按名字猜测为固定 selector 并收入消息发送还原白名单；例如 `jobsSelectorBlock`、`onImageLoaded` 的调用必须分别保持 `receiver.jobsSelectorBlock(block)`、`receiver.onImageLoaded(image)`，不能生成不存在的 `jobsSelectorBlock:` / `onImageLoaded:`。若历史脚本已生成 `[receiver getter:argument]`，必须按配对括号完整恢复为点语法 Block 调用，并以真实声明、编译和冷启动共同验证，避免“头文件未声明消息但警告被 `-w` 隐藏”继续演变为运行期 `unrecognized selector`。
- Block Getter 之间不得形成无终止条件的跨 Getter 互调或别名环，例如 `byA` 的 Block 内执行 `self.byB(value)`，而 `byB` 又 `return self.byA`；这种表达会依赖分类加载顺序，最终以双节点递归栈溢出。主入口的 Block 内核必须直接读写底层系统属性或调用真实契约 selector，别名 Getter 才可以单向 `return self.byMain`。迁移后必须运行 `scripts/audit_oc_block_getter_cycles.rb`，新工程 Pods、新工程应用 / Demo 和老工程均必须 `cycles=0`；已确认有状态终止条件的合法状态机环只能以 selector 集合精确收入脚本白名单，不得按文件或目录整体跳过。
- 同一进程镜像内，同一类的同一种类（`+` 或 `-`）不得由两个 Category / 实现重复提供同名 Block Getter。重复实现即使编译通过，也会让最终 IMP 取决于链接与 Category 加载顺序，不能以“当前两个内核相同”豁免；应把声明和实现收回唯一的真实类型 DSL，AutoSupplement 只保留具体 DSL 尚未覆盖的 selector。迁移后运行 `scripts/audit_oc_duplicate_category_block_getters.rb <Jobs 自维护源码根...>`，新工程和老工程都必须 `duplicate_getters=0`。已确认完全同内核的存量重复，可先用 `scripts/deduplicate_identical_oc_block_getters.rb` 干跑；默认只在同一宿主 / 同一本地 Pod 内消重。跨 Pod 使用 `--cross-module` 前必须先把公开头、podspec 依赖和调用方 import 收到真实所有者，禁止只删实现、依赖宿主 App 偶然链入另一份副本。
- `dealloc` / `.cxx_destruct`、`+load`、`+initialize` 以及 `init` / `new` / `alloc` / `copy` / `mutableCopy` 方法族是固定安全例外：它们涉及 ARC 所有权、对象尚未初始化或已经析构、Runtime 装载顺序，不能为了形式统一创建捕获 `self` 的 Block 或搬移内核。审计中必须以 `runtime-contract` / `objc-family` 明确列出，不能伪装成已 Block 化；只有存在经过编译和生命周期验证的专用方案时才单独处理。
- `dealloc` 内也不得调用会在 getter 外层执行 `@jobs_weakify(self)` 的 Block 门面；对象进入析构后再注册弱引用会触发 Objective-C Runtime fatal。析构清理保留不捕获 `self` 的传统入口，普通路径另设 `jobsXxx` Block 门面；`dealloc` 直接调用传统入口，不能写成 `self.jobsXxx()`。
- Block 调用不继承 Objective-C “向 `nil` 发消息安全返回零值”的语义：`nullableReceiver.jobsAction()` 会先从 `nil` 取得空 Block，再调用空函数指针而 `EXC_BAD_ACCESS`。凡接收者可能为空，必须先以局部变量或条件判断守卫，再调用 Block；守卫后的行为要与迁移前 `[nullableReceiver action]` 等价。
- 契约门面的 Block 返回类型必须保持原方法返回类型，Block 入参必须保持原方法唯一入参类型；trampoline 只获取并同步执行 Block，不插入异步、缓存、重排、副作用或业务兜底。Block 内继续保留原来的 `super` 调用、提前返回、可用性判断与异常路径；原实现依赖 `_cmd` 时要固定为原 selector，避免迁入 `jobsXxx` 后语义漂移。
- 所有 Block typedef 继续集中在 `JobsBlock`：先按“返回类型 + 入参类型”复用现有定义，确实缺失再补；不在业务 Pod、`JobsOCDefs` 或分类头里散落同签名 typedef。底层依赖必须保持单向，先拆除 `JobsBlock` 对使用方的反向类型依赖，再让需要 Block API 的 Pod 直接依赖 `JobsBlock`，禁止用循环 Pod 依赖换取头文件可见。
- 上层功能代码的单行对象属性写入不得出现 `receiver.property = value`，必须改为 `receiver.byProperty(value)` 或实际所有者上的 `jobsSetXxx(value)` Block 门面；缺 DSL 时先在属性真实归属类型补齐，再改调用点。只豁免 DSL / 属性 setter 自身的底层实现、结构体字段写入、系统要求的固定 ABI 和经核对无对象 DSL 语义的纯局部计算；不得把 `center.y = ...` 这类 C 结构体字段误改成对象 Block。
- `audit_oc_property_assignment_dsl.rb` 的命中只是候选：只有同时解析出接收者真实静态类型、该类型或其父类 / Category 真实声明了目标 Block，且调用 target 的头文件依赖能看到该声明时，才能改写。禁止仅凭“全工程存在同名 `byXxx`”运行全局 `--apply`；无法证明接收者类型或声明可见性时必须标成 `unverified-receiver`，留给编译器或人工确认，不得自动改写。`JobsOCDSL`、`*+DSL.m` 和属性 setter 的底层实现必须保留一次真实 setter / 赋值，防止 `byBackgroundColor` 误套到 `UIView`、`UILabel.byValue` 被误当成任意 Model 的 `byValue`，或 DSL 内核自调用递归。
- 点语法链中间步的 Block 返回类型必须保持当前真实接收者类型。出现链条降级时，在真实子类拥有者的 DSL 补同名、返回子类的入口，保持一镜到底。不得拆链、重复书写接收者或错放到无关 Category。
- 把 `nullableReceiver.property = value` 改成 `nullableReceiver.byProperty(value)` 会改变 Objective-C 的 nil 语义：给 nil 发 setter 消息安全，但先从 nil 取得 Block 再执行会触发 `EXC_BAD_ACCESS`。任何可能为空的中间接收者都必须先保存为静态类型局部变量并判空，再调用 Block DSL；不得仅因声明未标 `_Nullable` 就假定运行期一定存在。冷启动若出现地址接近 `0x10` 的 Block 调用崩溃，优先用 LLDB 核对这类 nil Block 执行，并把修复同步到 OC 新、老对应实现。
- 调用点改成 `receiver.byXxx(value)` 前，必须先把 typedef、所有者声明和实现纳入接收者所在的真实 Pod / App target，再以该 target 的编译结果验证。“方法在另一个类、另一个 Pod 或 PCH 间接可见”都不是当前接收者可调的证据；编译出现 `property 'byXxx' not found`、`called object type ... is not a function` 时，优先追溯静态类型和当前 target 的公开头，不用 `id` / 强转或无关 Category 掩盖。
- 一个 Block API 只有同时满足“`JobsBlock` 中的 typedef + 消费 target 真实可见的所有者声明 + 已加入链接 target 的唯一实现 + 调用点”才算闭环。任一段缺失都不能用 PCH、`-w`、偶然链入的其它 Pod 或 Runtime 动态派发掩盖；必须至少经过头文件可见性编译、链接和冷启动三层验证。私有辅助类也要保持全局唯一类名；OC 老工程把两套功能同时编入一个 target 时，不得因批处理将 `_FooEntry` / `_BarEntry` 合并成同名实体，否则会产生 Objective-C class / ivar 重复符号。
- 类属性必须保持类级语义：`Prop_* (class)` / `@property(class, ...)` 的写入门面固定生成为 `+byXxx`，对应 setter 声明也是 `+setXxx:`，Block 返回 `Class _Nullable` 并 `return self`；禁止生成 `-byXxx` 或返回实例对象。扫描器必须同时记录属性的 `class` 标记和方法的 `+` / `-`，不能只按 selector 名判断“已经存在”。
- 生成 DSL 前先展开接收者宏和别名，例如 `JobsAppTool` 实际是 `JobsAppTools` 单例表达式时，必须把能力落到 `JobsAppTools`；禁止据宏名生成 `@interface JobsAppTool`、`@class JobsAppTool` 或对应 typedef。宏接收者、类接收者和实例接收者必须在计划表中分栏确认。
- DSL 的声明和实现必须落在真实所有者。系统公共属性进入 JobsOCDSL 对应类型或 JobsSystemAPIDSLSupplement；外援扩展属性进入其对应的 Jobs 自建 Extra / 分类，应用私有属性进入应用类型。以真实归属定位，不从搜索命中的第一个同类型 Category 推断归属。
- 属性审计必须带当前 SDK、`Pods/` 公开头和工程公开头作为 `--type-root`，最终 `missing-dsl=0`、`missing-import=0`、`unverified-receiver=0`。`missing-import` 要通过正确的公开头与 podspec 依赖解决，不能依赖 PCH、另一个 Pod 的偶然 Category 或编译顺序；`unverified-receiver` 必须补静态类型解析、真实所有者 DSL 或人工确认，不得直接批量改写。
- 懒加载 getter、工厂或配置方法必须“一镜到底”：`_object = Type.jobsInit()` 后直接继续整条链，不得先分号再以 `_object` 起第二条链；同一配置块中主接收者只允许出现一次。子对象使用现有父子 Block DSL 进入，不回退 `_object.child.property = ...`。
- 模型装配也必须落在属性的真实所有者：给自建 Model 补返回该 Model 的 `byXxx` Block，子模型通过 父级入口继续主链；不在 Demo 里临时包一层 setter，也不重启 子链。
- DSL 调用内嵌 `jobsMakeXxx(...)` 时必须核对括号层级：`receiver.byXxx(jobsMakeXxx(^{ ... }))` 只有“工厂 + DSL”两层右括号，继续链写成 `})).byNext(...)`，结束写成 `}));`；不得产生 `})))` / `})));`。批量替换数组工厂等调用后，必须编译覆盖真实语法层级。
- 全量迁移前后先运行 `scripts/audit_oc_functional_block_apis.rb`，再用 `scripts/audit_oc_block_typedef_coverage.rb` 对齐 `JobsBlock` 类型覆盖；普通功能方法按确认计划运行 `scripts/migrate_oc_functional_block_plan.rb`，然后必须运行 `scripts/remove_oc_redundant_block_wrappers.rb` 删除无契约证据的传统薄包装，不得把“已有 Block 门面”统称为 `compatibility-wrapper` 后跳过。系统回调、协议、selector、Target-Action、外部 ABI 等固定契约使用 `scripts/migrate_oc_fixed_block_facades.rb` 生成原 selector trampoline + `jobsXxx` Block 门面，属性 setter 误迁移再按审核计划运行 `scripts/restore_oc_fixed_property_setter_facades.rb`，既有 `sharedManager`、旧分类同名 selector 等遗留冲突再用 `scripts/ensure_oc_legacy_selector_block_facades.rb` 收口，然后必须运行 `scripts/ensure_oc_fixed_block_trampoline_dispatch.rb` 将所有 trampoline 绑定到定义类 IMP，并运行 `scripts/restore_oc_recursive_block_kernel_dispatch.rb --apply` 恢复同名一参数固定 selector 的消息派发。最后用 `scripts/rewrite_oc_same_file_block_message_calls.rb --apply`、`scripts/audit_oc_block_call_sites.rb`、`scripts/ensure_oc_zero_argument_block_calls.rb --same-file-self-only --selectors-file <selectors.txt>`、`scripts/audit_oc_nullable_block_invocations.rb`、`scripts/ensure_oc_block_return_nonnull.rb --apply`、`scripts/audit_oc_duplicate_category_block_getters.rb`、`scripts/audit_oc_property_assignment_dsl.rb`、`scripts/ensure_jobsblock_imports.rb`、`scripts/ensure_jobsdefines_imports.rb --apply` 和 `scripts/ensure_oc_protective_imports.rb --apply` 收口点语法、`self.selector()`、`[self selector]()`、nullable 接收者、Block 空性、Category 重复 IMP、属性写入、调用与 import；`rewrite_oc_same_file_block_message_calls.rb` 默认只改 `self`，其它接收者必须用 `--selector` 显式放行且先核对静态类型，禁止因当前文件恰好存在同名 Block 就把 `UIApplication.openURL`、`JSContext.evaluateScript` 等系统调用改成 Block；`ensure_jobsdefines_imports.rb` 的定义是“把完整双通道移到 `.h` 并从 `.m` 删除”，`ensure_oc_protective_imports.rb` 则把其它顶层 `__has_include` import 块同样上提；二者都不是向 `.m` 插入 import。`--same-file-self-only` 只能修复语义明确的独立调用语句，必须排除存在 setter 的 Block 属性、Block 变量赋值、返回 Block 以及门面转发，不得把 `self.onTick = block` 或 `return self.byXxx` 误改为执行 Block。nullable 审计命中只表示需要结合初始化与控制流复核，确认可空时补守卫，不能机械忽略或盲目批量改写。每次必须分别传入 OC 新工程 `JobsByPods/`、OC 新工程应用 / Demo 源码、OC 老工程 Jobs 源码三类根目录，并在功能 API 和调用点两个审计中都通过 `--contract-root` 纳入当前 SDK 的 `System/Library/Frameworks`、真实 `Pods/` 源头、`*.framework/Headers`、手工第三方头和工程内仍在编译的外援公开头；不能只传 UIKit / Foundation，也不能只传一个未确认会递归跟进 symlink 的 `Pods/Headers/Public`，否则 AVFoundation、CoreBluetooth、ZFPlayer、[**Flutter**](https://flutter.dev/) 等同名 selector / 属性会被误判为漏写 `()` 或漏收 Block。契约豁免必须有可检索依据；最终同时反扫旧 selector 消息调用、漏写 `()` 的 0 参 Block 调用、显式 `weakSelf` / `strongSelf` 模式、`dealloc` 内弱引用 Block 门面、nullable 接收者直接执行 Block 和错误的 `#endif#import`。硬验收除 OC 新、老两个 App workspace 的 Debug 模拟器构建通过外，还必须把两个 App 安装到模拟器并冷启动到根页面，检查生命周期无重入、无 `EXC_BAD_ACCESS` / 栈溢出；只有 `BUILD SUCCEEDED` 不足以验收此类改造。
- 生成 typedef 时必须把本轮所有 `unmatched` 覆盖报告一次性合并传给 `scripts/ensure_oc_functional_block_typedefs.rb`；该脚本维护的是完整自动生成区，不能只拿最后一小批报告覆盖前面已经生成且被现有方法签名引用的类型。生成后重新跑 typedef coverage，必须达到 `unmatched=0` 才能迁移方法。
- Block 方法参与点语法链时，typedef 和方法声明必须返回当前具体主对象或业务声明的精确类型；禁止为省事统一返回裸 `id`，否则下一个子类 DSL 会静态降级或误判成普通属性。编译出现“called object type is not a function”时，先检查同名属性 / 外部 category / 系统 selector 冲突；保留固定入口并把 Block 改名为 `jobsXxx`，不要通过强转掩盖冲突。

### 1.11、<span id="header-import-order">`*.h` 头文件 `#import` 排序</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每次新写、修改或批量整理 OC 头文件导入区，都必须同时全文扫描 OC 新项目和老项目中 Jobs 自己维护的 `*.h`；不只修用户点名文件，也不只扫当前子 Pod。继续排除 `Pods/`、`JobsByPods/ManualByOCPods@Pods/`、生成目录和确认的外援第三方源码。
- [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 头文件顶部先写一般性 `#import`，再写双通道保护性 `#if __has_include(...)`。一般性写法和双通道保护性写法之间保留一个空行。
- 一般性 `#import` 优先写系统 / Apple / Darwin / 底层头文件，再写本文件直接依赖的普通头文件；越靠近底层越靠上，例如 ObjC runtime / message、C 系统库、`CoreFoundation`、`Foundation`、`UIKit`、`WebKit`、`AVFoundation` 等系统头按底层到上层排列。
- Jobs 自己写的代码里，系统 / Apple / Darwin / ObjC runtime 头文件必须写在对应同名 `*.h` 文件的一般性 import 区域，`*.m` / `*.mm` 不单独导入。不限于 `#import <objc/runtime.h>`：例如 `<objc/message.h>`、`<Foundation/Foundation.h>`、`<UIKit/UIKit.h>`、`<WebKit/WebKit.h>`、`<AVFoundation/AVFoundation.h>`、`<AudioToolbox/AudioToolbox.h>`、`<Photos/Photos.h>`、`<Security/Security.h>`、`<CommonCrypto/CommonCrypto.h>`、`<os/lock.h>`、`<pthread.h>`、`<sys/sysctl.h>`、`<stdint.h>`、`<ctype.h>` 等都按这条执行。即使只有实现文件里调用相关 API，也要由同名头文件统一承接。
- 如果已经写了 `#import <UIKit/UIKit.h>`，则同一个 import 区域不再重复写 `#import <Foundation/Foundation.h>`，因为 `UIKit` 已经包含 `Foundation`。
- OC 文件（`*.h` / `*.m` / `*.mm`）的 `#import` 区段中，相邻的单行 `#import` 必须紧挨排列，中间不得留空行；双引号和尖括号导入均遵守。把“普通单行 `#import`”和“完整双通道保护块”视为相邻导入单元：只要相邻两个单元中任意一个是双通道保护块，两者之间必须且只能保留一行空行。这覆盖普通↔双通道、双通道↔普通、双通道↔双通道三种组合；双通道块内部四段结构仍紧凑连写，不插入空行。

  ```objc
  #import "SceneDelegate.h"
  #import "SceneDelegate+UISceneDelegate.h"
  ```

- OC 新项目中 Jobs 自己维护的 `*.m` 文件，每条 `#import "xxx.h"` 必须独占一行，行尾说明移到独立注释行；相邻的双引号 `#import` 之间不得保留空行，必须紧挨排列。文件头注释与第一条 import 之间、最后一条 import 与正文之间仍各保留一个空行，不把导入区粘到文件头或正文。
- 上述 `*.m` 双引号 import 排版使用 `scripts/normalize_oc_m_quoted_import_layout.rb <OC 新项目根目录...>` 先干跑，确认范围后加 `--apply`；应用后必须二次干跑到 `changed_files=0 invalid_lines=0 blank_gaps=0`。脚本必须复用 `jobs_oc_ownership.rb` 过滤所有权，继续排除 `Pods/`、`ManualByOCPods@Pods/`、生成目录和他人源码。
- `#import` 导入区和下面的正文内容区之间必须保留一行空行。正文内容区包括 `NS_ASSUME_NONNULL_BEGIN`、`@interface`、`@implementation`、`@protocol`、`@class`、`typedef`、`NS_INLINE`、`static`、`#pragma` 等；例如 `#import "DefineProperty.h"` 后面不能紧贴 `NS_ASSUME_NONNULL_BEGIN`，必须空一行。
- 双通道保护性区域先写外源性 Pod，再写内源性 Pod。外源性 Pod 指 OC 项目 `Pods/` 目录下的模块；内源性 Pod 指 OC 项目 `JobsByPods/` 下除 `ManualByOCPods@Pods/` 以外的模块。
- 内源性 Pod 的双通道保护性写法排序：`JobsOCProtocols` 靠前，中间写其他内源 Pod，`JobsBlock` 和 `JobsOCDefs` 靠后；其中 `JobsOCDefs` 通常作为宏定义兜底放在最后。
- 跨模块保护性 import 承接 `1.4` 的边界规则：公开依赖写同名 `*.h`，外部 Pod 固定导入聚合头，例如 `#import <ZFPlayer/ZFPlayer.h>`；不要在双通道块里拆成多个内部子头。
- OC 新旧工程的应用层 / Demo 只要使用 Pod，不区分 Jobs 自建 Pod 还是外源 Pod，都必须由调用文件的同名 `*.h` 承接“尖括号模块入口 + 双引号 fallback”的双通道聚合头；`*.m` / `*.mm` 禁止裸写 Pod 聚合头或内部子头。比如实现层的 `JobsBaseUI/UIViewController+BaseNavigationBar.h` 必须上提并收成 `JobsBaseUI/JobsBaseUI.h`，`JobsViewPush/JobsViewPush.h` 也必须整体上提。
- “聚合头”以自建 Pod 根入口头、上游公开入口头、modulemap 或 CocoaPods umbrella 实际导出的入口为准；不能把当前恰好需要的分类 / 协议 / 类子头冒充聚合头。若上游确实没有总入口，只能登记明确的上游主入口例外，不能静默漏扫。
- 应用层 Pod import 全量整理使用 `scripts/ensure_oc_application_pod_imports.rb --project-root <工程根目录> --apply <应用层源码目录...>`：脚本必须排除 `Pods/`、`JobsByPods/`、`ManualByOCPods@Pods/`、生成代码和非 Jobs 源码，先一次性处理完整范围，再以不带 `--apply` 的二次干跑确认 `headers=0 implementations=0 unresolved=0`。
- 带 `HAS_*` / `JOBS_*_HAS_*` 能力宏的可选 Pod 保护块是完整语义单元；必须保留 `#elif`、成功 / 失败分支宏值和无 Pod 回退路径，批量脚本不得为收成四段导入而丢掉宏或改变可选能力语义。
- 新旧工程都纳入同一轮时，先完成两边迁移与静态审计，再统一编译各自 target；不要每修改一个文件就触发一次编译。编译报错按模块边界集中修复，修复后重新跑迁移器和编译验证。
- Jobs 自己写的 `*.m` / `*.mm` 不允许出现 `#if __has_include(...)` / `#elif __has_include(...)` 包住 `#import`、`#define HAS_*` 或 fallback import 的保护性块；这些块必须整体移到同名 `*.h`。实现文件如果还需要可选能力判断，只能使用同名头文件定义好的 `HAS_*` 宏。
- Jobs 自己写的普通业务 `*.m` / `*.mm` 顶部默认只保留自身同名头文件；除当前 Pod 内部确需引用自身 `Support` 私有支援文件外，其它类、Cell、Model、聚合头、DSL 头和跨模块头都应上提到同名 `*.h`。
- 批量改完 OC import 后，必须全文扫描 Jobs 自维护范围内的 `.m` / `.mm`：`rg -n --glob '*.m' --glob '*.mm' --glob '!Pods/**' --glob '!JobsByPods/ManualByOCPods@Pods/**' "__has_include" .`。只要实现文件命中，就继续上提到同名头文件：保护性 import 整体迁移；可选能力判断改成同名头文件定义 `HAS_*` 宏后由 `.m` 使用宏判断。目标是 Jobs 自维护 `.m` / `.mm` 不直接出现 `__has_include`。
- 历史老工程可能存在多个同名头、同名类或功能副本；不得把 `rg` 命中的第一份当成编译器实际看到的版本。必须结合 `.m` 的真实 `#import`、target membership、build log 里的 include stack（必要时使用 `-H`）或预处理结果确认解析路径；只修未参与当前 target 的副本等于没修。若多份 Jobs 副本都在不同受支持 target 中生效，必须同步修改或先安全收敛唯一来源，不能依赖 Header Search Paths 偶然选中。
- 批量改完 OC 系统头 import 后，必须全文扫描 Jobs 自维护范围内的 `.m` / `.mm`：`rg -n --glob '*.m' --glob '*.mm' --glob '!Pods/**' --glob '!JobsByPods/ManualByOCPods@Pods/**' '^#import <(objc/|Foundation/|UIKit/|WebKit/|AVFoundation/|AudioToolbox/|Photos/|Security/|CommonCrypto/|Core[A-Za-z]+/|QuartzCore/|ImageIO/|MobileCoreServices/|UniformTypeIdentifiers/|os/|sys/|libkern/|XCTest/|pthread\\.h|stdint\\.h|stdio\\.h|stdlib\\.h|string\\.h|ctype\\.h)' .`。只要命中 Jobs 自己写的实现文件，就把系统头上提到同名 `*.h`；如果没有同名头或该文件是明确第三方源码，必须在最终说明中标出原因。
- 双通道保护性写法固定保持四段结构，不要拆散：

  ```objc
  #if __has_include(<MJRefresh/MJRefresh.h>)
  #import <MJRefresh/MJRefresh.h>
  #else
  #import "MJRefresh.h"
  #endif
  ```

- 例如 `JobsModel` 和 `JobsBlock` 这两个模块之间，必须写成下面这样：

  ```objc
  #if __has_include(<JobsModel/JobsModel.h>)
  #import <JobsModel/JobsModel.h>
  #else
  #import "JobsModel.h"
  #endif

  #if __has_include(<JobsBlock/JobsBlock.h>)
  #import <JobsBlock/JobsBlock.h>
  #else
  #import "JobsBlock.h"
  #endif
  ```

### 1.12、<span id="xcode-markdown">Xcode 工程里的 [**Markdown**](https://markdown.cn) 文档引用</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 工程范围内的 Markdown 文档统一命名为 `README.md`。遇到历史遗留的 `xxx.md` 文件时，改为 `xxx.md/README.md` 这种“同名目录包裹 README”的结构，避免同一目录下多个说明文件互相抢名。
- `README.md` 只作为文档引用存在，可以在 [**Xcode**](https://developer.apple.com/xcode) 左侧导航中展示，但不得加入 `Sources`、`Resources`、`Copy Files`、`Headers` 等任何 Build Phase，不进入编译、打包或资源拷贝环节。
- 批量整理 Markdown 后必须同步检查 `*.xcodeproj/project.pbxproj`：`PBXFileReference` 应指向新的 `README.md` 路径；如果发现 `*.md in Sources`、`*.md in Resources`、`*.md in Copy Files` 或 `*.md in Headers`，必须移除对应 `PBXBuildFile` 和 Build Phase 条目，只保留文件引用。

### 1.13、<span id="build-script-readme-sync">安装与构建挂载脚本的 README 同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- OC 新、老项目新增或修改 `pod install` 外援脚本、Xcode 编译 / 编译后挂载脚本及其调用配置时，必须在同一任务更新受影响项目根 `README.md` 的“特色一览”；移除挂载也要修正文档，不能只改脚本或脚本目录 README。
- 必须加载并执行 [jobs-podspec 的安装与构建脚本同步规则](../jobs-podspec/SKILL.md) 1.6.2 节，核实触发时机、行为、产物、日志、开关与失败边界，并逐一对账 OC 新旧工程的实际挂载差异。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
