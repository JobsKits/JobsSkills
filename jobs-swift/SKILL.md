---
name: jobs-swift
description: 当任务涉及 Swift 语法、系统类创建工厂、JobsSwiftDSL、文件与导入组织、本地 Swift Pod、Swift UIKit／SwiftUI 的 JobsByPods 到 JobsProds 的同步、Core/Resource、点语法链式调用、代码可读性或 return self 收口时使用。
---

# Jobs <u>[**Swift**](https://www.swift.org/)</u> 写作规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、Swift 写作规范](#swift-writing)
  - [1.1、Jobs DSL 总体思想](#dsl-principles)
    - [1.1.1、Swift 底层自建 API 与公共 CodeSnippets 强制同步](#api-snippets-sync)
  - [1.2、文件基座与依赖导入](#file-foundation)
    - [1.2.1、switch / case 分支注释](#switch-case-comments)
  - [1.3、YES 常量导入](#swift-yes-import)
  - [1.4、可读性优先的提行与缩进](#readable-layout)
  - [1.5、本地 Swift Pod 修改后的工程同步扫描](#local-pod-sync)
  - [1.6、Swift 项目 Podfile / Podfile.deps 脚本边界](#podfile-script-boundary)
  - [1.7、安装与构建挂载脚本的 README 同步](#build-script-readme-sync)
  - [1.8、Swift 业务网络](#swift-networking)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本技能由 `💻JobsCodexConfigs/AGENTS.md` 拆分而来，保留原有 Jobs 工作规范。只有当前任务命中本技能描述时才加载本文件，避免把所有细则长期塞进全局上下文。

涉及界面实现时，加载 [Swift GUI 实现规范](../jobs-gui/references/platforms/swift.md)。

- UIKit／SwiftUI 的主题色集中在宿主现有语义色表。保持调用 API 稳定，分别沿用窗口有效 traits 或环境 colorScheme；具体见[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。
- Jobs Swift 业务使用已有的闭包接口接收事件。JobsIM 的进程内通知统一用 JobsByUIKit 的 NSObject+通知：发送用 `post`，接收用 `onNotification`，保持通知名、对象过滤、载荷及交付队列。实例订阅由宿主持有，`removeNotification` 按名称解除该宿主的闭包订阅。同名订阅需要分别解除时，使用返回独立 `JobsNotificationToken` 的入口，保留 token 并在各自生命周期边界取消。控件、手势及其它事件复用 Swift 基座已提供的闭包入口，业务层不写 `#selector` 或 `onSelector`。按回调生命周期选择捕获方式，防止循环引用、重复绑定或提前注销。嵌套逃逸闭包按任务完成所需的对象逐层表达强弱持有关系，并验证页面退出后资源得到释放、仍须完成的工作能够收尾。系统推送权限与调度仍归 UserNotifications。

## 一、<span id="swift-writing"><u>[**Swift**](https://www.swift.org/)</u> 写作规范</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 1.1、<span id="dsl-principles">Jobs DSL 总体思想</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Jobs 的 Swift / [**OC**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) DSL 本质是一套命名和调用思想：用点语法 + 链式语法让对象从创建、配置到调用尽量一路设置下去，减少散落赋值和割裂的中间变量。
- Swift 侧“Jobs 自己写的代码”固定指主工程 + `JobsByPods/` 下 Jobs 自建本地 [**Pods**](https://cocoapods.org/)；排除根目录 `Pods/`、`JobsByPods/ManualBySwiftPods@Pods/` 和确认的外援第三方源码。扫描、批改、回归和编译都按这个边界执行。
- Swift 修改前必须确认文件所有权：标准 Jobs 文件头、仓库历史或用户明确指定可以作为 Jobs 自有 / 已接管维护的依据，仅有 `Jobs*` 目录名或位于本地 Pod 内不能单独证明所有权。文件头、版权、路径或上游来源显示为他人编写的 Pod 源码、供应商源码、生成代码一律不改；所有权不明确时先排除并报告，只有用户明确点名授权后才处理。
- `JobsByUIKit` / `JobsSwiftDSL` 等自建 Pod 里的当前实现是 Swift Jobs API 的唯一权威源；公共 CodeSnippets 只是辅助使用记录，不能反过来定义 API。写代码前先核对封装实现，再参考代码块的命名和组织；两者冲突时以最新封装为准，并反哺修正代码块。
- Jobs 自维护的上层 Swift 代码不直接调用已纳入 Jobs 封装体系的系统 API：创建走已用的 Jobs 工厂，属性与方法走 `JobsSwiftDSL`。发现系统 API 还没有对应封装时，先在正确的自建 Pod / 类型层补齐封装，再回到调用方落地，不把裸调用当成长期兼容方案。
- Jobs 自维护调用方创建任何 [**Apple**](https://www.apple.com/) 系统类时都必须先进入同类型的 Jobs 类级创建 DSL，不以“这个类型还没有封装”为由保留裸 `Type()`、`Type.init(...)`。继承 `NSObject` 且使用无入参构造的系统类统一写 `Type.jobsMake { object in ... }`；已有更具体创建语义时复用或补齐同类型 `Type.make { object in ... }`。系统初始化器只允许存在于对应工厂底层实现。
- 带初始化参数的系统类必须由真实类型提供对应类级 `make` 重载，例如 `NSUserActivity.make(activityType:configure:)`，由工厂内部调用 `NSUserActivity(activityType:)`；调用方传入初始化参数和配置 closure，不直接调用系统构造器。OC 同语义入口按 Block 点语法写成 `Type.initByXxx(arguments)`，两侧保持职责平行而不强求同一语法。
- 系统类实例创建后，当前类型自己声明的属性、0 入参实例方法和 1 入参实例方法全部使用 `JobsSwiftDSL`：属性写入使用 `byProperty(value)`，无入参方法使用 `byAction()`，单入参方法使用 `byAction(value)`。除查询或明确终止动作外，DSL 必须返回 `Self` / 当前具体类型以维持一镜到底；缺入口时先补真实所有者 DSL，再改调用方。
- 构造审计覆盖 Swift 主工程与 `JobsByPods/` 下 Jobs 自建本地 Pods；排除根目录 `Pods/`、`ManualBySwiftPods@Pods/`、生成代码、第三方和所有权不明源码。`super.init(...)` / `self.init(...)`、初始化方法实现本身、系统固定生命周期、系统回调已经交付的实例，以及 Jobs 类级创建 DSL / 工厂的底层实现属于明确边界，不得机械替换。
- 全量构造审计运行 `scripts/audit_swift_system_class_construction.rb --sdk-root "$(xcrun --sdk iphonesimulator --show-sdk-path)" <Swift 主工程与 JobsByPods 根...>`；输出的 `zero-argument` 必须进入 `Type.jobsMake { ... }` / 专用 `Type.make { ... }`，`parameterized` 必须进入真实类型 `Type.make(arguments, configure:)`。`factory_hits` 只统计工厂底层允许保留的原生构造，不能拿它抵消调用方 `issues`；最终要求调用方 `issues=0`。
- 对已经显式导入 `JobsSwiftDSL`，或导入了通过桥接文件重新导出 DSL 的 `JobsByUIKit`，且能够确认继承 `NSObject` 的无入参系统类，可先运行 `scripts/migrate_swift_zero_argument_system_construction.rb --sdk-root "$(xcrun --sdk iphonesimulator --show-sdk-path)" <源码根...>` 干跑，再加 `--apply`；脚本只把 `Type()` 收成 `Type.jobsMake { _ in }`，不猜测带参初始化器、不自动补 Pod 依赖。应用后必须二次干跑到 `replacements=0` 并编译所有受影响 target；能把后续配置放进创建 closure 时，继续人工收成同一 closure 内的一条 `byXxx` 链。
- 上述限制作用于调用方；`JobsByUIKit` / `JobsSwiftDSL` 等封装的底层实现为了承接系统管线可以调用系统 API，但不得从实现层反向复制裸调用到业务层。每次新写或修改 Swift 代码后，都要按同一映射反扫整个 Swift 自维护范围，不只修被点名文件。
- Jobs 二次封装 API 不得因底层 Apple API 过期就机械复制 `@available(..., deprecated: ...)` 到自己的公开声明，不得让上层调用 Jobs API 仍出现系统 deprecated 警告。在封装实现内用 `#available` 选择新 API 与旧系统回退，必要时再用私有的 availability helper 把旧 API 限制在其真实可用的系统区间；警告不向调用方外溢。
- 调用方不得围绕同一个 Jobs 封装再补 `#available` 分支、重复调新旧 API 或改用裸系统 API；发现这类补丁时，先修正 `JobsSwiftDSL` / `JobsByUIKit` 内部封装，再删掉上层兼容分支，并在 Swift、OC 新工程与 OC 老工程对应封装中做同语义回归。
- 只有 Jobs 公开 API 自身已无法维持语义、决定废弃，且已提供可用的 Jobs 替代入口时，才能对外标记 deprecated；message 必须指向 Jobs 替代 API，不能只复制 Apple 的底层提示。
- Jobs DSL 的第一性是对系统 API 的二次封装。Swift / OC 两侧允许因语言、closure / Block、范型、可选值、返回类型等差异采用不同实现形态，但判断是否应该补 DSL 时，永远先看对应系统 API 是否属于当前类型的覆盖范围，而不是先看另一侧代码是否已经存在同形态实现。
- Swift 侧 DSL 命名与 OC 侧保持同源：统一使用 `by` + 首字母大写的属性名、单参数方法名或一个参数语义名。
- 遇到 `Bool` 属性且系统名以 `is` 开头时，DSL 名省略 `is`，例如 `isSelected` 写成 `bySelected(...)`，`isEnabled` 写成 `byEnabled(...)`，保持 Swift / OC 两侧命名平行。
- DSL 覆盖范围不只限于 Apple 原生 API。Jobs 自建 Model、配置对象、业务基础对象也要按同一套思路封装；Swift 侧新增模型 DSL 时，应优先对齐 OC 侧 `JobsModelDSL` 的语义命名和调用方式。
- 对系统 API 进行二次封装成 JobsSwiftDSL 时，覆盖标准是当前类型自己声明的全部属性、0 个入参数方法、1 个入参数方法。父类已有能力放在父类 DSL，不在子类重复铺开；有返回值的方法默认也要返回 `Self` / 当前主对象并标注 `@discardableResult`，除非该能力天然是查询或明确的终止动作。
- Swift 虽然不需要像 OC 一样集中定义大量 Block typedef，但闭包参数命名、返回 `Self`、`@discardableResult` 和链式收口要保持稳定，让调用方可以一路点下去。除明确的终止动作外，Swift DSL 不写只执行副作用却返回 `Void` 的方法；优先返回 `Self` 或当前主对象类型，避免链条中途断掉。
- Swift / OC 两侧面对同一个 Apple API 或同一个 Jobs 自建模型语义时，应尽量保持 DSL 名称、参数语义、调用顺序平行；发现一侧缺失时，优先补齐缺失侧，而不是在业务代码里回退到裸赋值。
- “一镜到底”覆盖 Swift 中所有已支持 Jobs 点语法 / 链式语法的对象，包括 Model、配置对象、请求对象和业务基础对象。在同一个创建闭包、懒加载闭包、配置方法或连续配置语义中，主对象变量只能作为整条链的起点出现一次；后续必须继续 `.byXxx(...)`、`.jobsXxx(...)` 或其它返回当前主对象的点语法，不得再出现第二段 `object.byXxx(...)`、`object.method(...)` 或 `object.property = ...`。
- 子对象配置不用 `object.child.xxx` 另起一条链。优先在父对象真实属性层提供并使用 `byXxxBlock(...)`、`byXxx { child in ... }` 或等价闭包 DSL；子对象在闭包内同样只起链一次，闭包结束后返回父对象继续原链。
- 若现有 DSL 返回 `Void`、降级成父类或无法从子对象回到主链，先在属性真实归属层补齐“返回 `Self` / 当前具体对象”的 DSL 或父子对象闭包 DSL，再改调用方。第三方类型缺入口时，在 Jobs 自有的适配层为该类型增加链式扩展，内部调用第三方实际提供的 setter 或方法，保留其配置顺序和副作用。
- 真正的查询取值、控制流分支、系统 / 第三方回调中无法保持同一主对象的参数、值类型 `inout` 构建器，以及明确的终止动作可以独立表达；终止动作必须位于链尾。连续多个返回 `Void` 的终止动作按真实接收者分别调用。外部构建器遵循其原生语义，不为表面单链强行拼接。
- 全量回归时运行 `scripts/audit_swift_application_chains.rb <Swift 主工程与 JobsByPods 源码目录...>`，定位同一语义块中重复起链、已有 DSL 覆盖的裸赋值与裸方法。审计必须使用 `scripts/jobs_swift_ownership.rb` 确认 Jobs 所有权，并排除 `Pods/`、`ManualBySwiftPods@Pods/`、生成代码、供应商源码和归属不明文件；命中一种对象后继续反扫其它对象类型，不只修用户举例的控件。
- 当一条链中先调用父类 DSL 会导致返回类型降级时，必须先完成当前类本层 DSL，再进入父类 DSL；如果后续仍需要回到子类能力，应补充能返回 `Self` / 主对象的 DSL，而不是拆成第二个接收者调用。
- 写 DSL 示例、[**Xcode**](https://developer.apple.com/xcode) 代码片段和工程配置文档时，点语法以行为最小单位提行书写，方便按行删除或注释。跟在某一行 DSL 后面的解释统一用两根双斜杠 `//`；单独成行的段落说明统一用三根双斜杠 `///`。
- 懒加载属性和局部对象的创建与配置可以由单个表达式完成时，直接从相应的工厂或构造器续接返回 `Self` 的 DSL。省去仅为设置属性再返回同一对象的局部变量、立即执行闭包及显式 `return`。组件的配色、文案、回调和静态约束按配置顺序成链，回调沿用所需的弱捕获。确需创建闭包时，就地配置传入的实例，并在此绑定一次性手势和无障碍操作，避免重新访问同一懒属性。导航项等依赖宿主就绪的挂载在相应生命周期完成一次。依赖数据、主题或权限的更新留在实际变化时执行。
- 写 Swift 代码、DSL 示例或 `lazy var` 代码块前，先核对实际封装 API，再查看公共 CodeSnippets 中是否已有可复用的 Xcode 代码块；代码块未过时时，优先沿用其命名、占位符和链式组织方式。
- 如果本轮更新了 Swift 侧封装、JobsSwiftDSL、事件闭包或固定写法，必须同步检查并反哺公共 CodeSnippets 里的相关 `.codesnippet`，让代码块示例跟真实 API 保持一致；不要让片段继续传播旧封装、旧命名或散落赋值写法。
- 公共 CodeSnippets 里的 Swift 代码片段默认采用“全暴露写法”：列全常用配置、操作和兼容分支，优先使用 Jobs 已验证的封装，供使用者按需求删减。完善片段后按同一写法反扫应用层，将 Jobs 自维护范围内已受 DSL 覆盖的裸赋值和 API 调用收口。
- DSL 示例每个属性、状态、事件或操作各自独立成行。单参数入口优先；要表达非默认状态且确需额外参数时才使用多参数入口。

#### 1.1.1、<span id="api-snippets-sync">Swift 底层自建 API 与公共 CodeSnippets 强制同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 涉及 Swift 底层自建 API、工程框架文档或公共 CodeSnippets 时，必须先读取同目录附件 [项目路径与同步映射](./项目路径与同步映射.md#swift-sync-paths)，定位工程文档与公共代码块，再执行下列强制同步。
- 但凡新增、删除、重命名或改变 `JobsSwiftBaseDefines`、`JobsSwiftBlock`、`JobsSwiftDSL`、`JobsByUIKit`、公共协议、基础组件公开入口等底层自建 API，同一任务必须同步核对 Swift 对应实现、公开入口、相关 Pod / 根 README、宿主 Demo、Swift 工程框架文档和公共 CodeSnippets；某项没有对应内容时也必须完成检索，并在交付中明确说明无需修改。
- 如果该 API 在 OC 新工程或 OC 老工程存在同语义封装，同时核对两侧对应实现和命名；不能因本轮只在 Swift 落码就跳过语义对齐检查。
- 工程文档和 CodeSnippets 都不是 API 权威源。更新前必须以 Jobs 自维护源码、公开入口和可运行 Demo 核对真实签名；相关 `.codesnippet` 至少使用 `plutil -lint` 校验。

### 1.2、<span id="file-foundation">文件基座与依赖导入</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每个 Demo 列表有自己的真实目录。列表 Cell 如果再打开一级列表，就再建该子列表目录，逐层归档，直到能单独运行的最小 Demo。
- 每个最小 Demo 的页面、专用模型、控件和资源集中在一个功能目录，允许直接用列表名称命名中文目录。公共组件按共同职责归位。导航栏只显示通顺的功能名称，去掉冗余的「Demo」或「的 Demo」，保留类名、测试标识和导航路由。

- Jobs 自己维护的 <u>[**Swift**](https://www.swift.org/)</u> 文件顶部注释必须使用完整 Jobs 模板：第一行文件名，第二行模块名，第三行空注释行，第四行 `Created by Jobs on yyyy年M月d日，星期X.`。新建文件、迁移文件、整理旧文件或用户点名头注释不规范时，都要补齐；不要保留只有文件名和模块名的简化头。文件头注释区域和 `import` 导入区域之间必须保留一个空行，不能让注释块的最后一行 `//` 紧贴 `import`。

  ```swift
  //
  //  JobsClass.swift
  //  JobsClass
  //
  //  Created by Jobs on 2026年5月13日，星期三.
  //

  import UIKit
  ```

- 模板中的文件名必须匹配当前文件真实名称；模块名优先写当前类型、功能模块或所属框架的稳定名称，不确定时先参考同目录同类文件，不要机械写成占位的 `JobsClass`。
- 默认坚持“一个文件一个类型”。除非是同一主类型的短 extension、私有 enum、typealias、轻量协议或确实必须和主类型同文件表达的局部声明，否则不要把多个独立 class / struct / enum 写进同一个 `.swift` 文件。
- 拆出来的 Swift 类型必须使用真实类型名文件名、完整 Jobs 文件头和最小必要 `import`。新增主工程文件时要同步检查 Xcode 文件引用和 target membership；新增 Swift Pod 文件时同步检查 podspec / Podfile / README / 生成物刷新边界。
- 本地 Swift Pod / Swift 工程源码遵循“类型或成组文件用同名目录包裹”：一个类型的主 `.swift`、同名 extension、资源适配文件，或混编时同一基名的 `.h` / `.m` 成组文件，不在功能目录根部平铺散落；用不含后缀名的稳定名称建目录，例如 `JobsRefreshConfig/JobsRefreshConfig.swift`。聚合入口、README、podspec、Package 清单等根入口文件可以留在根部。
- `Core` 只放代码且只能有一层真实目录，禁止磁盘上出现 `Pod名@Pods/Core/Core/...`，也不要用 podspec / Package / Xcode 分组再虚拟包一层 `Core`。移动后同步 podspec / Package / Xcode 引用、README / SwiftDoc 和 Development Pods 展示。
- `Resource` 和 `Core` 平级，承载 `*.plist`、`*.xcprivacy`、图片、字体、音视频、`*.bundle`、`*.xcassets`、`*.strings`、`*.json` 等非代码资源；`Resource` 是真实磁盘目录，不是 podspec / Package 虚拟分组，没有资源时不强制创建。
- <span id="swift-import-layout"></span>Jobs 自维护的 <u>[**Swift**](https://www.swift.org/)</u> 源码将导入紧凑排成一段。文件头、导入区和正文之间各空一行，导入区内的来源组、普通语句和纯导入条件编译块紧邻排列。
- 导入先排系统框架，再排外源第三方依赖，最后排 `JobsByPods` 与同工程的 Jobs 自维护模块。每组按模块名长度从短到长，同长度保留原有相对次序。系统导入行省略说明，第三方和 Jobs 自维护模块在行尾用对齐的 `//` 写简短中文用途说明。同一文件的导入说明使用同一起始列。
- 保留 `#if`／`#elseif`／`#else` 的分支归属与平台可用条件，以及 `@testable`、`@_exported`、`@preconcurrency` 等导入属性。在同一分支内分类和排序。单一来源的纯导入块可整体归入对应组。混合来源的条件块保留分支边界，按分支整理。条件编译块含有 `typealias`、类、扩展、`@main` 或业务代码时整体属于正文。

  ```swift
  import UIKit
  import Foundation
  #if canImport(SnapKit)
  import SnapKit         // 约束布局
  #endif
  import JobsByUIKit     // UIKit 控件封装
  import JobsSwiftBlock  // 闭包类型封装
  ```

- 整理后核对导入集合、条件和属性保持原义，运行 Swift 解析或工程构建。适用于 UIKit、SwiftUI 及 JobsIM iOS 的主工程、自维护本地 Pods 和测试源码。
- 本地 Pod 化框架按真实依赖显式引入。`JobsSwiftBlock` 提供闭包封装；未由已验证桥接入口重新导出的依赖须显式导入。缺依赖时先检查 `Podfile` 和本地 Pods。

#### 1.2.1、<span id="switch-case-comments">`switch` / `case` 分支注释</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 项目中 Jobs 自己维护的新增、修改和存量回归代码，只要使用 `switch`，每个 `case` 的分支说明都必须使用独立一行的 `///`，放在该分支紧邻上方并与 `case` 保持同缩进；禁止写成 `case ...: // ...` 或把分支说明接在单行执行语句末尾。枚举定义处已有注释不能替代 `switch` 使用处的独立分支注释。
- 已有的行尾分支说明应保留原语义并上移为 `///`；编译器、lint 或格式化工具控制注释不当作分支说明，必要时保留原位并另补 `///`。多个枚举值合并在同一个 `case` 时写一条覆盖全部值的独立注释；连续的多个 `case` 标签每个分别写。`default` / `@unknown default` 同样使用独立 `///` 说明兜底或未知值处理语义。

  ```swift
  switch displayMode {
  /// 处理多行尾部截断模式
  case .multiLineTailTruncation:
      break
  /// 未匹配已知分支时执行兜底处理
  default:
      break
  }
  ```

### 1.3、<span id="swift-yes-import">`YES` 常量导入</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 中的 `YES` 是 `JobsSwiftBaseDefines` 为对齐 OC 写法提供的全局常量。任何在可执行 Swift 代码中使用 `YES` 标识符的 `.swift` 文件，都必须显式 `import JobsSwiftBaseDefines`，不依赖其它 Pod 转导出；定义 `YES` 本身的文件、注释或字符串里的 `"YES"` 不算使用。
- 每次触碰 `YES` 用法后，必须反扫整个 Swift 归属工程并人工剔除注释/字符串误报；不只扫本轮修改文件。

### 1.4、<span id="readable-layout">可读性优先的提行与缩进</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 多参数函数、方法、初始化器及下标的声明，在左括号或左方括号后换行，每个形参独占一行并相对声明缩进一级。结束括号独立成行，退回声明所在层级。
- 多参数调用的首个实参紧跟左括号，后续实参在逗号后换行，参数标签或无标签实参的起始列对齐首个实参。右括号跟最后一个实参。初始化器调用、下标访问及内层调用采用相同排法，内层按自己的首个实参对齐。长实参和复合条件在表达式内部按语义展开。
- 有尾随闭包时，最后一个实参后接右括号和闭包开头，例如 `) { [weak self] in`。捕获项保持完整，闭包正文相对调用所在行缩进一级，结束花括号退回调用层。保留原有参数标签、顺序和捕获方式，以 Swift 解析或编译核对。

  ```swift
  func applyColor(
      to label: UILabel,
      using traits: UITraitCollection
  ) {
      label.byTextColor(
          IMUI.foreground.resolvedColor(with: traits)
      )
  }
  ```

  ```swift
  private lazy var emojiButton = composerIcon("face.smiling",
                                              key: "composerEmoji",
                                              id: "chat.composerEmoji") { [weak self] in
      self?.toggleComposerPanel(.emoji)
  }
  ```

- `Set` 和 `Array` 的多元素字面量一行一个元素。首项紧跟 `[`，后续各项在逗号后换行并对齐首项，`]` 跟在末项后。适用于显式类型、类型推断、调用实参和 `Set([...])` 中的数组。嵌套容器逐层按本层首项对齐，元素内部的调用、闭包仍按各自规则展开。

  ```swift
  let keys: Set<String> = ["instanceURL",
                           "instanceProfile",
                           "instanceDeployment",
                           "instanceTrustFingerprint",
                           "user:" + profile,
                           "epoch:" + profile,
                           "instanceCA:" + address,
                           "language",
                           "theme",
                           "fontScale"]
  ```

- 空容器和单元素容器可保持紧凑。按语法和上下文识别元素边界，保留原有顺序、逗号及注释归属。字典、类型标注、下标、闭包捕获列表及已知的 `OptionSet` 选项不套用此规则。
- 只改主工程及 `JobsByPods/` 中经[所有权核查](#dsl-principles)的 Jobs 自有源文件。遇到本地 Pod 引用，沿路径定位维护源，排除外援 Pod、手工第三方、归属不明的代码以及 `pod install` 或 `pod update` 会重建的安装副本和生成文件。
- 纯格式刷新只改空白、换行和缩进。语句之间仅用于分隔的分号可改为换行，字面量中的分号不动。保留参数标签、顺序、类型、默认值、属性标记、泛型、closure 签名及全部实现。字符串 / 多行字面量、注释内容和生成区不做机械拆行。修改前保存当前磁盘基线，修改后核对 token、字面量、注释与语法树等价（仅规范化语句分隔分号），执行变更文件语法检查及 `git diff --check`，不以格式任务顺带改 API 或逻辑。
- Swift 函数、方法、条件分支、循环、闭包、懒加载和配置代码正常提行、逐层缩进。多变量声明拆为逐条声明，不把完整实现压到一行，不用分号串联多个动作。块结束后 `return` 独立成行。混编工程中的 OC 文件按 [OC 可读性规则](../jobs-objective-c-pods/SKILL.md#readable-layout) 处理。
- closure / Block 的参数与捕获列表放在开头，Swift 的 `in` 同行，正文从下一行开始，右花括号独立收口；正文每条语句 / 布局约束独立一行。嵌套分支继续展开，不能只拆最外层却留下紧凑内层。无参数或隐式参数的 closure 同样按块排版。
- 不保留非空实现的“一行式”：函数 / 局部函数、初始化器、closure、计算属性、`get` / `set`、条件 / 循环及 `switch` 分支中的实际语句都充分展开。左花括号跟声明或条件，正文另起行并逐层缩进，右花括号独立成行；赋值和 `return` 分别占行，不能只拆参数却把函数体压在同一行。空实现可保持 `{}`；只有纯 `case` 声明的短枚举可保留用户示例中的紧凑形式，它不属于执行语句的一行实现。

  ```swift
  @discardableResult public func byMode(_ m: Mode) -> Self {
      mode = m
      return self
  }

  func sel(
      _ comp: Int,
      _ row: Int
  ) {
      picker.selectRow(row,
                       inComponent: comp,
                       animated: false)
  }
  ```

- 多个继承类型逐项提行，每行一个。首项留在冒号后，后续项分别对齐首项。有父类时，各协议从父类的下一行起各占一行。泛型内部的逗号属于泛型参数列表。适用于 `class`、`struct`、`enum`、`actor`、`protocol` 和 `extension` 的继承 / 遵循列表。类型定义左花括号与首个正文成员之间保留一个空行；多行定义头仍把左花括号跟在最后一个继承类型后。空类型与下面的短纯 `case` 枚举不强造空白正文。

  ```swift
  public final class BRDatePicker: BRBasePicker<Date>,
                                   UIPickerViewDelegate,
                                   UIPickerViewDataSource {

      public enum Mode { case ymd, ym, y }
  }
  ```

- 同一接收者的配置组成一条链。首个 DSL 动作与接收者同一行，后续每个动作单独一行，相对链的起始行缩进一级，同级点号对齐。含多参数或闭包的动作先完成其内部排版，下一个动作回到同级点号的位置。保留求值顺序、捕获策略、返回类型及生命周期。

  ```swift
  view.byBackgroundColor(IMUI.composerFill)
      .byBorderWidth(1)
      .byCornerRadius(Self.composerRadius)
  ```

- 提行以真实语法为界：`if` / `guard` 等头部表达式中，尾闭包后的成员调用若移到下一行会改变解析，保留安全的同行连接 `}.member(...)`；不能为了外观强拆链条或改写表达式。普通语句中的链式动作仍按上述规则展开。
- 这是一类全局可读性问题，用户指出一处紧凑写法时，应反扫当前任务归属工程的 Jobs 自维护 Swift 范围并统一整改，排除外援、生成代码和未点名的来源工程；同步修正相关示例和 CodeSnippets。检索 `};return` / `}return`、同一行多个语句、单行函数 / closure、同一行多个 DSL 配置作为候选，人工剔除字符串、注释及合法语法后修正；使用语法检查和必要构建验证，不靠换行数量宣称完成。

  ```swift
  search.byAddTo(view) { [unowned self] make in
      make.top.equalTo(gk_navigationBar.snp.bottom)
      make.left.right.equalToSuperview()
      make.height.equalTo(100)
  }
  return self
  ```

### 1.5、<span id="local-pod-sync">本地 Swift Pod 修改后的工程同步扫描</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 但凡修改本地 Swift Pod，不管是新增、删除、重命名、调整源码、公开 API、资源、podspec、`Podfile.deps` 还是依赖关系，都必须扫描整个 Swift 归属工程里使用到这个 Pod 的代码并同步更新。不能只改 `JobsByPods/Pod名@Pods` 目录，也不能只改 podspec。
- Swift UIKit 或 SwiftUI 的 Jobs 自建 `JobsByPods` 变更后，除本工程扫描外，还必须在同一任务执行[共享依赖变更与 JobsProds 同步](../jobs-objective-c-pods/项目路径与同步映射.md#jobsprods-shared-dependencies)，同步实际使用该 Pod 的其他调试工程及 JobsProds 工程。
- 扫描范围至少包括主工程源码、Demo 入口、`import Pod名`、类型名 / 方法名调用、其它 Pod 的 podspec 依赖、`Podfile` / `Podfile.deps`、README / SwiftDoc / 技术文档和脚本中的 Pod 名。涉及重命名时，要同步处理目录名、文件名、类名、菜单文案和依赖声明，避免源码里留下旧名。
- `Pods/`、`Podfile.lock`、`PodspecDependencyReport` 等生成物如果本轮没有执行 `pod install` 或报告生成流程，不手工硬改，但最终必须明确标出仍需刷新；如果执行了生成流程，则要把生成物里的旧 Pod 引用一起确认干净。

### 1.6、<span id="podfile-script-boundary">Swift 项目 `Podfile` / `Podfile.deps` 脚本边界</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 项目的 `Podfile.deps` 只维护 `pod` 依赖定义，不直接执行外部脚本；外部脚本统一由 `Podfile` 调用，避免依赖清单掺入副作用。
- Swift UIKit、SwiftUI 及 JobsProds 的 `Podfile` / `Podfile.deps` 依赖排版执行[依赖选项列对齐](../jobs-podspec/SKILL.md#podfile-option-alignment)。
- Swift UIKit、SwiftUI 及 JobsProds 的 iOS 工程遵循 [Pod 依赖版本策略](../jobs-podspec/SKILL.md#pod-version-policy)。
- 采用或调整 `Podfile` / `Podfile.deps` 解耦时，必须加载 [jobs-podspec 的解耦、展示与脚本边界](../jobs-podspec/SKILL.md) 1.6.1 节，执行逐条依赖声明、Xcode 红钻引用态与工程完整性的共同验收。
- `Podfile` 中所有 `ScriptsByPods`、`.command`、`.sh`、`.rb` 脚本调用，以及 `load` 外部 [**Ruby**](https://www.ruby-lang.org) 文件，都必须先判断文件是否存在。脚本不存在、`chmod +x` 失败或脚本执行失败时，默认只打印告警并跳过，不影响 `pod install` 主流程。
- [**Flutter**](https://flutter.dev/) / [**Unity**](https://unity.com/) / [**CodeGraph**](https://github.com/colbymchenry/codegraph) / PodspecDependencyReport 这类脚本都按可选增强处理；只有用户明确指定某脚本是强制门禁时，才允许 `raise` 阻塞。
- 新增脚本入口优先复用 `jobs_run_external_script(...)` 等统一 helper，避免在 `Podfile` 中散落裸 `system(script_path)`。

### 1.7、<span id="build-script-readme-sync">安装与构建挂载脚本的 README 同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 项目新增或修改 `pod install` 外援脚本、Xcode 编译 / 编译后挂载脚本及其调用配置时，必须在同一任务更新项目根 `README.md` 的“项目配置支持”；移除挂载也要修正文档，不能只改脚本或脚本目录 README。
- 必须加载并执行 [jobs-podspec 的安装与构建脚本同步规则](../jobs-podspec/SKILL.md) 1.6.2 节，核实触发时机、行为、产物、日志、开关与失败边界，并完成受影响工程的文档对账。

### 1.8、<span id="swift-networking">Swift 业务网络</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 业务 API 请求统一使用 Jobs `JobsNetworking`。业务层不得直接调用 [**AFNetworking**](https://github.com/AFNetworking/AFNetworking)、[**YTKNetwork**](https://github.com/yuantiku/YTKNetwork) 或 [**Alamofire**](https://github.com/Alamofire/Alamofire)；JobsNetworking 内部使用的实现库由封装层管理。只在项目明确保留旧兼容适配器时，才显式安装相应依赖，不能让模板依赖无意带入旧网络栈。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
