# Jobs [**Swift**](https://www.swift.org/) GUI 实现规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、原生工程、类型组织与导入](#swift-native-gui)
- [二、视图工厂、颜色、字体、动画与公共代码块](#swift-gui-dsl)
- [三、UIButton 强制封装与 YES 调用](#button-yes-contract)
- [四、子视图的懒加载与持有](#lazy-view-creation)
- [五、SnapKit 强制布局与 byAddTo](#snapkit-layout)
  - [5.1、无警告约束与临时布局阶段](#constraint-verification)
  - [5.2、主题缺陷的全局修复与回归](#theme-regression)
  - [5.3、iOS 文字与背景对比、主副标题层级](#ios-theme-contrast)
- [六、导航栏与图标资源](#navigation-configuration)
  - [6.1、图标资源规则](#icon-resources)
- [七、控制器组织方式](#controller-organization)
- [八、页面 API 回退、空态与远程图片](#frontend-fallback)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 修改 Swift 的原生视图、导航、控件、主题或布局时读取本附件。通用交互执行 [GUI 主规范](../../SKILL.md)，语言 DSL、所有权、Pod 与 CodeSnippets 同步执行 [Swift 语言规范](../../../jobs-swift/SKILL.md)。

## 一、<span id="swift-native-gui">原生工程、类型组织与导入</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 从零启动或重建 Swift 原生 iOS 项目时，读取[原生工程蓝本与专项要求](../../../jobs-software-project/软件项目开发与交付规范.md#ios-native-baseline)，以 Swift UIKit 基础工程为蓝本，优先复用 JobsByPods；布局用 SnapKit，业务网络统一 JobsNetworking。前端路线尚未确认或仍在需求补填阶段时，先按 [jobs-software-project](../../../jobs-software-project/SKILL.md)询问选型并生成留白／标红文档。已有明确 SwiftUI 或其它项目方案不静默替换，普通局部修改不触发重建；DSL、Podfile 和挂载细节继续按 [Swift 语言规范](../../../jobs-swift/SKILL.md)与 [Pod 工程规范](../../../jobs-podspec/SKILL.md) 执行。
- 控制器文件尤其不能顺手塞 model、cell、view、helper class。发现 `*VC.swift`、`ViewController*.swift`、`*Cell.swift` 里混入独立类型时，优先拆成独立文件，并按真实职责放到同目录或 `Model` / `View` / `Cell` 子目录。
- <u>[**Swift**](https://www.swift.org/)</u> 界面文件的导入按[导入区排版](../../../jobs-swift/SKILL.md#swift-import-layout)。`UIKit`／`AppKit` 的平台判断统一收在文件顶部。

  ```swift
  #if os(OSX)
  import AppKit
  #elseif os(iOS) || os(tvOS)
  import UIKit
  #endif
  #if canImport(SnapKit)
  import SnapKit         // 约束布局
  #endif
  import JobsByUIKit     // UIKit 控件封装
  import JobsSwiftBlock  // 闭包类型封装

  final class DemoVC: BaseVC {
  }
  ```

- `#if os(OSX)` / `#elseif os(iOS) || os(tvOS)` / `#endif` 的 GUI 平台导入块只包含 `import AppKit` 和 `import UIKit`。
- 本地 Pod 化框架默认按项目既有能力引入：`JobsByUIKit` 提供 UI / 链式调用 / 导航栏等能力，`JobsSwiftBlock` 提供闭包封装能力。缺依赖时先检查 `Podfile` / 本地 Pods，不要在业务文件里绕开封装重新实现。

- 生日表单按 [iOS 生日选择](../../SKILL.md#ios-birthday-picker) 使用 `BRPickerViewSwift` 的年月日滚轮，SwiftUI 沿用项目的桥接入口。

## 二、<span id="swift-gui-dsl">视图工厂、颜色、字体、动画与公共代码块</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 值类型和类型推断写法也属于系统 API 调用：基础色、系统调色板和动态语义色已有 `JobsCor` 同名入口时，统一写 `JobsCor.clear`、`JobsCor.white`、`JobsCor.systemRed`、`JobsCor.label`、`JobsCor.secondaryLabel`、`JobsCor.systemBackground`、`JobsCor.systemGray3` 等，不能因编译器能从参数推断 `UIColor` 就保留 `.white` / `.systemRed` / `.label` / `.systemBackground`；RGB、灰度、HSB 颜色使用 `UIColor(r:g:b:a:)` / `UIColor(gray:alpha:)` / `UIColor(h:s:b:a:)` / `UIColor(hex:)`，不得回退到 `UIColor(red:green:blue:alpha:)`、`UIColor(white:alpha:)`、`UIColor(hue:saturation:brightness:alpha:)`。使用 `JobsCor` 的文件必须显式 `import JobsSwiftBaseDefines`，并按本地 Pod 边界补直接依赖。
- 系统字体使用 `JobsSwiftBaseDefines` 的 `JobsFont.systemFont`、`JobsFont.boldSystemFont`、`JobsFont.italicSystemFont`、`JobsFont.monospacedDigitSystemFont`、`JobsFont.monospacedSystemFont`、`JobsFont.preferredFont` 等精确等价入口；不能为了“看起来像 Jobs API”而拿 PingFang、SFPro 或语言字体族替换系统字体并造成字形 / fallback 语义漂移。类型推断的 `.systemFont(...)` 同样要收口；调用文件显式 `import JobsSwiftBaseDefines`。
- 路径创建使用 `JobsByUIKit` 的 `UIBezierPath.make(...)` 重载，路径编排使用 `JobsSwiftDSL` 的 `byMove`、`byAddLine`、`byAddArc`、`byClose`、`byAppend`、`byUsesEvenOddFillRule`、`byFill`；视图动画 / 转场使用 `UIView.jobsAnimate`、`jobsAnimateWithCompletion`、`jobsAnimateWithOptions`、`jobsAnimateWithSpring`、`jobsAnimateKeyframes`、`jobsAddKeyframe`、`jobsPerformWithoutAnimation`、`jobsTransition`、`jobsTransitionFromViewToView`。这些终止动作允许返回 `Void`，调用方不直接使用 `UIView.animate/transition/animateKeyframes/addKeyframe/performWithoutAnimation`。
- 空图片使用 `UIImage.make()`；`UIAction` / `UIMenu` 创建分别使用 `UIAction.make(...)` / `UIMenu.make(...)`；`UIBarButtonItem` 使用当前 `make(title:)`、`make(image:)`、`make(systemItem:)`、`make(customView:)` 及 `flexible()` / `fixed(...)`，不在调用方直接调用系统初始化器。
- 对 `UITableViewCell.textLabel` / `detailTextLabel` 这类已由 Cell DSL 覆盖的属性，直接使用 Cell 层 `byText`、`byDetailText`、`byTitleFont`、`byDetailTitleFont`、`byTitleCor`、`byDetailTitleCor` 等入口，让 `cell` 只出现一次。
- 视图装配的真实归属要按签名区分：不带约束的 `.byAddTo(superView)` 位于 `JobsSwiftDSL`；带 SnapKit 约束闭包的 `.byAddTo(superView) { make in ... }` 位于 `JobsByUIKit`。纯装配不为使用一参数 API 额外引入 SnapKit，约束重载也不回退到 `addSubview`。
- [**SnapKit**](https://github.com/SnapKit/SnapKit) 的 `ConstraintMaker` 等外部构建器按原生语义逐条约束，不为表面单链强行拼接。
- 写 Swift GUI 配置、视图懒加载或控件 DSL 示例前，先核对实际封装 API，再查看公共 CodeSnippets 中是否已有可复用的 Xcode 代码块；代码块未过时时，优先沿用其命名、占位符和链式组织方式。
- 如果本轮更新了 Swift GUI 侧封装、导航栏 API、事件闭包或固定写法，必须同步检查并反哺公共 CodeSnippets 里的相关 `.codesnippet`，让代码块示例跟真实 API 保持一致；不要让片段继续传播旧封装、旧命名或散落赋值写法。
- 公共 CodeSnippets 里的 Swift GUI 代码片段默认采用“全暴露写法”：常用配置、事件、装配、约束和兼容分支尽量完整列出，让使用者按需求删除或注释，不让使用者临场补 API。片段必须优先传播 JobsSwiftDSL、JobsByUIKit、JobsSwiftBlock 和项目既有导航/事件封装，不能为了示例短而退回裸系统 API。
- 每次完善或纠错 Swift GUI 代码片段后，必须按同一写法反扫 Swift 工程应用层，重点查 `rowHeight =`、`contentInset =`、`scrollIndicatorInsets =`、`contentInsetAdjustmentBehavior =`、`backgroundColor =`、`delegate =`、`dataSource =` 等已有 DSL 覆盖的裸赋值。命中 Jobs 自己维护的主工程或本地 Swift Pod 代码时改成链式；外援 `Pods/`、`ManualBySwiftPods@Pods/` 和确认为第三方源码的目录不处理。
- GUI DSL 示例颗粒度必须细：一个属性、一个状态、一个事件、一个装配动作分别独立成行，不把标题、颜色、字体、图片、内边距等多个意图合并到一行。若同一能力同时存在单参数和二参数写法，默认首选单参数写法；二参数写法只在确实需要表达 `.selected`、`.disabled`、`.highlighted` 等非默认状态差异时使用。

## 三、<span id="button-yes-contract">`UIButton` 强制封装与 `YES` 调用</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 项目中 Jobs 自己维护的主工程和本地 Swift Pod，只要创建、配置或驱动 `UIButton`，必须使用 `JobsByUIKit` 和 `JobsSwiftDSL` 已有封装，禁止在调用方直接使用系统初始化、属性赋值、`setXxx(...)`、`addTarget(...)`、`UIAction` 或 `sendActions(for:)`。固定排除根目录 `Pods/` 和 `JobsByPods/ManualBySwiftPods@Pods/`；确认为外援第三方源码的目录也不改。
- 按钮创建优先使用 `JobsByUIKit` 工厂：`.system` 对应 `UIButton.sys()`，`.custom` 对应 `UIButton.custom()`，其它系统类型对应 `UIButton.close()`、`.detailDisclosure()`、`.infoLight()`、`.infoDark()`、`.contactAdd()`。调用方禁止写 `UIButton()`、`UIButton(frame:)`、`UIButton(type:)` 或 `UIButton(configuration:)`；如现有工厂缺少某种初始化语义，先在 `JobsByUIKit` 补齐工厂，再回到调用方使用。
- 标题、字体、颜色、图片、背景图、边距、对齐、配置和状态分别使用 `.byTitle(...)`、`.byAttributedTitle(...)`、`.byTitleFont(...)`、`.byTitleColor(...)`、`.byImage(...)`、`.byBgImage(...)`、`.byContentEdgeInsets(...)`、`.byImageEdgeInsets(...)`、`.byTitleEdgeInsets(...)`、`.byContentHorizontalAlignment(...)`、`.byConfiguration(...)`、`.bySelected(...)`、`.byToggleSelected()`、`.byEnabled(...)` 等 DSL。读取状态优先使用 Jobs 查询入口，例如 `jobs_effectiveState`。遇到尚未覆盖的 `UIButton` 系统 API，先补到 `JobsSwiftDSL` / `JobsByUIKit`，不得在业务代码中回退到裸系统 API。
- 按钮向外透露的主标题、副标题、前景图和无障碍文案必须与“此刻再次点击会执行的动作”一一对应，不能只描述当前状态或长期挂一个模糊图标。按钮行为因选中态、展开 / 收起、开始 / 停止、明 / 暗主题等状态发生切换时，必须在同一状态变更链路同步刷新全部对外表述；例如当前为明亮主题且下一次点击会切到黑夜，应显示“切换为黑夜”和对应图标，菜单展开后则应改为“收起操作”而不是继续显示“展开操作”。
- `UIButton` 虽继承自 `UIView`，但按钮可见背景和圆角必须按独立配置管线处理：调用方不使用通用 `UIView.byBackgroundColor` / `UIView.byCornerRadius` 或直接操作 `button.layer` 作为按钮背景 / 圆角的最终实现。[**iOS**](https://developer.apple.com/ios/) 15+ 优先通过 `UIButton.byConfiguration(...)` 及 `UIBackgroundConfiguration.byBackgroundColor(...)` / `byCornerRadius(...)` 写入 `UIButton.Configuration.background`，旧系统回退必须由 `JobsSwiftDSL` / `JobsByUIKit` 的 `UIButton` 专用封装内部承接；如当前缺少新旧管线统一入口，先补封装再改调用方。依赖动态高度的胶囊按钮先按设计默认高度设置初始圆角，再在真实布局完成后校准，不能等定时器或后续事件才首次圆角化。
- 点按、追加点按、长按、追加长按分别使用 `.onTap`、`.onTapAppend`、`.onLongPress`、`.onLongPressAppend`；代码触发点按使用 `.performTap()`。
- `UIButton` 调用方至少显式 `import JobsByUIKit`；当前 `JobsByUIKitDSLBridge` 会 `@_exported import JobsSwiftDSL`，因此按钮代码可直接使用 `byXxx`。纯 `JobsSwiftDSL` 消费方或未引入 `JobsByUIKit` 的本地 Pod 要显式 `import JobsSwiftDSL`，不依赖无关 Pod 的传递导入。
- 使用 `YES` 时遵守 [Swift 基础常量导入规则](../../../jobs-swift/SKILL.md#swift-yes-import)。
- 每次触碰 Swift 按钮用法后，必须反扫整个 Swift 归属工程并人工剔除注释/字符串误报；不只扫本轮修改文件。

  ```swift
  import JobsByUIKit
  import JobsSwiftBaseDefines
  private lazy var actionButton: UIButton = {
      UIButton.sys()
          .byTitle("确定")
          .byTitleFont(JobsFont.systemFont(ofSize: 16, weight: .semibold))
          .byTitleColor(JobsCor.white)
          .byEnabled(YES)
          .onTap { [weak self] sender in
              guard let self else {
                  return
              }
              self.submit(sender)
          }
  }()
  ```


## 四、<span id="lazy-view-creation">子视图的懒加载与持有</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 子视图默认使用“代码块闭包 + `lazy var`”创建和配置；初始化、基础属性、轻量事件绑定尽量收口在同一个代码块里，装配方法只负责触发懒加载、添加层级、部署约束或做极少量编排。
- 凡是创建后会进入页面视图层级、绑定约束 / 事件 / delegate、参与页面生命周期，或未来可能被刷新、显隐、换肤、重配的 UI / 交互对象，都必须提升为所属类型的 `private lazy var` / `private var` 属性并保留引用。禁止在 `viewDidLoad`、`setup*`、`build*`、`make*`、`configure*` 等方法里用局部 `let` / `var` 创建长期 UI 后直接添加；页面装配方法只消费 `self.xxx`。
- 固定唯一对象使用语义明确的单一属性；按数据重复生成的行、按钮、StackView、ScrollView 等使用带元素类型的数组 / 字典属性统一持有。动态重建时先移除旧视图并清理集合，再创建并立即写入持有集合，保证每个已展示对象都能从所属类型取回引用，不能用“数量不固定”作为不留引用的理由。
- 属性化改造必须反扫整个 Swift 工程的 Jobs 自维护范围。只排除系统 / 框架回调已经传入且生命周期由复用机制管理的对象、Jobs 工厂 / DSL 底层为完成封装而创建的临时对象，以及不会进入视图层级也不存在后续修改语义的纯计算临时值。
- 懒加载闭包内部必须用 JobsSwiftDSL 和项目既有 `byXxx` / `byAddTo` / SnapKit 收口：创建、配置、事件、进入父视图、约束链式完成。当前类型缺 DSL 时先补封装，不回退成散落的 `let view = UIView(); view.xxx = ...; parent.addSubview(view)`。

  ```swift
  private lazy var demoView: UIView = {
      UIView.jobsMake { demoView in
          demoView
              .byBackgroundColor(JobsCor.clear)
              .byAddTo(view) { make in
                  make.edges.equalToSuperview()
              }
      }
  }()
  ```

- 懒加载代码块不要变成第二个 `viewDidLoad`；涉及布局、网络、复杂业务状态时放到独立方法里。需要使用 `self` 的闭包要明确引用策略：UI 初始化闭包尽量不捕获 `self`；事件闭包默认 `[weak self]`，布局闭包按项目现有生命周期可使用 `[unowned self]`。


## 五、<span id="snapkit-layout">[**SnapKit**](https://github.com/SnapKit/SnapKit) 强制布局与 `byAddTo`</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Swift 项目中 Jobs 自己维护的 UI 布局必须统一使用 [**SnapKit**](https://github.com/SnapKit/SnapKit)，覆盖主工程和 Jobs 自建本地 Pods；继续排除 `Pods/`、`JobsByPods/ManualBySwiftPods@Pods/`、生成代码和确认的外援第三方源码。
- Jobs 自维护代码禁止直接使用系统 `NSLayoutConstraint` 体系，包括但不限于创建 `NSLayoutConstraint`、调用 `NSLayoutConstraint.activate(...)` / `deactivate(...)`，以及使用 `NSLayoutAnchor` / `NSLayoutXAxisAnchor` / `NSLayoutYAxisAnchor` / `NSLayoutDimension`、`topAnchor` / `leadingAnchor` / `widthAnchor` 等 Anchor API 生成约束。不得把系统约束包进 JobsSwiftDSL 后继续使用；底层和调用方都必须收口到 SnapKit。
- 首次约束使用 `snp.makeConstraints` / 带约束闭包的 `byAddTo`，常量更新使用保存的 `Constraint` 或 `snp.updateConstraints`，结构变化才使用 `snp.remakeConstraints`。需要真实 `frame` 的绘制、动画或路径计算只能在 SnapKit 布局完成后读取，不能用 `frame` 魔法值代替约束。
- 每次触碰 Swift UI / 布局代码后，必须在 Swift 工程的 Jobs 自维护范围反扫 `NSLayoutConstraint`、`NSLayoutAnchor`、`NSLayoutXAxisAnchor`、`NSLayoutYAxisAnchor`、`NSLayoutDimension` 和 `*Anchor.constraint(...)`；命中项目代码就改为 SnapKit，不能只修本轮文件。若命中外援 / 生成代码，只记录排除原因，不修改上游源码。
- 约束写进 Jobs 自己封装的 `byAddTo` API 里，添加视图和布局约束同步完成。

  ```swift
  demoView.byAddTo(view) { [unowned self] make in
      if view.jobs_hasVisibleTopBar() {
          make.top.equalTo(self.gk_navigationBar.snp.bottom).offset(10)
          make.left.right.bottom.equalToSuperview()
      } else {
          make.edges.equalToSuperview()
      }
  }
  ```

- 外层需要通过 `xxx.byVisible(YES)` 触发可见 / 唤醒时，按项目现有 API 调用；不要为了临时显示视图绕开封装直接改 `isHidden`。

  ```swift
  demoView.byVisible(YES)
  ```

- 约束优先表达“相对关系”，不要写死屏幕尺寸。遇到导航栏、顶部栏、底部安全区，优先使用现有封装方法判断，例如 `jobs_hasVisibleTopBar()`、`gk_navigationBar.snp.bottom`。

### 5.1、<span id="constraint-verification">无警告约束与临时布局阶段</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 新写或修改 UI 后，必须检查控制台 `Unable to simultaneously satisfy constraints`、`UIView-Encapsulated-Layout-*` 和 `UITableViewAlertForLayoutOutsideViewHierarchy`。按日志中的文件名、行号和视图层级反查创建点；禁止靠删除已成立的业务约束或关闭系统日志掩盖问题。
- `UITableViewCell` / `UICollectionViewCell` 在系统测量阶段可能临时获得 `44` 或 `0` 的封装高度。固定头部高度、折叠内容高度、上下边距等业务约束如果只在真实行高下成立，保留数值但把可压缩的一条设为 `999`；真实高度到位后布局不变，临时阶段让系统封装约束优先。
- 折叠容器不能同时以必选优先级声明“内容高度为 `0`”和“顶部、底部均保留正间距”。零高度约束或非关键底边约束使用 `999`，展开时只更新已保存的高度 `Constraint`，不重复叠加新约束。
- 视图或 TableView 尚未挂到 `window` 时，不调用 `layoutIfNeeded()`、`beginUpdates/endUpdates` 或为了主题刷新而 `reloadData()`。初始化阶段只准备数据；需要强制布局或刷新时用 `view.window != nil` 守卫，或延后到 `viewDidAppear` / `didMoveToWindow`。
- 首次创建用 `makeConstraints` / `byAddTo`，仅常量变化用保存的 `Constraint.update`，结构切换才用 `remakeConstraints`。禁止在复用、配置或 `layoutSubviews` 中反复 `makeConstraints` 叠加同义约束。
- 导航控制器、TabBar 子控制器和自定义 titleView 未获得真实容器尺寸时，不主动强制导航栏布局。根控制器切换先完成 `window.rootViewController` 和 `makeKeyAndVisible`，再刷新依赖真实宽高的 titleView、列表和安全区布局。

### 5.2、<span id="theme-regression">主题缺陷的全局修复与回归</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 用户指出任意一处主题切换异常时，按当前工程的共性问题处理：扫描主工程和 Jobs 自维护本地 Pods 的全部页面与主题链路，优先修复公共绑定，再处理剩余个例；不能只修截图中的控件。继续遵守所有权边界，不默认回写未点名的来源工程。
- 同步检查按钮背景及常态 / 选中 / 禁用 / 高亮文字、图标、导航、列表、输入、弹窗和富文本。`JobsCor` 的语义色写入 `UIButton.Configuration.background` 等值类型时不能假定自动更新；应在对应封装层绑定主题语义。富文本和 `CGColor` 存储已解析颜色，必须在主题中心更新后重新生成；订阅使用弱引用，避免在更新回调中再次注册绑定。
- 验收覆盖[目标端支持的全部主题](../../SKILL.md#theme-by-platform)、已创建 / 新创建控件、进入详情后返回及反复切换。检查文字与背景对比、状态保持和布局日志。页面测试通过真实设置入口切换，不能用同名 UserDefaults 启动参数固定主题后宣称切换成功。保留实际页面截图和必要的颜色回归测试。

### 5.3、<span id="ios-theme-contrast">iOS 文字与背景对比、主副标题层级</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 新建、绘制、复刻或修改 iOS 页面、主题色及文字样式时，必须读取并执行 [iOS 主题对比共同规范](../ios-theme-contrast.md)；适用于 [**UIKit**](https://developer.apple.com/documentation/uikit)、[**SwiftUI**](https://developer.apple.com/documentation/swiftui)、主工程与 Jobs 自维护 UI Pod。
- 配色先通过共同规范的可读性基线，再表达标题层级。UIKit 优先通过现有 Jobs 主题封装消费 `JobsCor.label`、`JobsCor.secondaryLabel` 与匹配的背景语义色；SwiftUI 复用宿主主题的同义颜色角色。语义色名称不能替代实际背景上的验收。


## 六、<span id="navigation-configuration">导航栏与图标资源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 导航栏统一使用 Jobs 自己封装的 `jobsSetupGKNav` API；简单页面只关心标题时使用简化配置。

  ```swift
  jobsSetupGKNav(title: "这里写标题")
  ```

- 复杂页面使用完整配置，把左右按钮、图片、点按、追加点按、长按等行为直接挂到链式 API 上，避免散落到多个选择器方法里。
- 单一功能 Demo 页的导航栏右上角最多显示一个业务触发入口。只有一项业务动作时可直接执行，多项业务动作使用与 Demo 总入口一致的下拉列表，入口文案／图标随下一次点击动作和菜单展开状态更新。聚合功能的 Demo 总面板按[主题与语言规则](../../SKILL.md#theme-and-language)设置切换入口。
- UIKit 与 SwiftUI 的独立设置页遵循[设置页交互](../../SKILL.md#settings-page-controls)，分别从公共导航配置和页面工具栏控制右侧入口，主题行沿用全局偏好。

  ```swift
  jobsSetupGKNav(
      title: "Demo 列表",
      leftButton: UIButton.sys()
          .byFrame(CGRect(x: 0, y: 0, width: 32.w, height: 32.h))
          .byImage("list.bullet".sysImg, for: .normal)
          .byImage("list.bullet".sysImg, for: .selected)
          .onTap { [weak self] sender in
              guard let self else {
                  return
              }
              sender.byToggleSelected()
              self.jobsSideDrawer?.toggleDrawer()
          }
          .onTapAppend { sender in
              print("追加的点按事件")
          }
          .onLongPress(minimumPressDuration: 0.8) { btn, gr in
              if gr.state == .began {
                  btn.byAlpha(0.6)
                  print("长按开始 on \(btn)")
              } else if gr.state == .ended || gr.state == .cancelled {
                  btn.byAlpha(1.0)
                  print("长按结束")
              }
          }
          .onLongPressAppend(minimumPressDuration: 0.8) { btn, gr in
              print("追加的长按事件")
          },
      rightButtons: [
          UIButton.sys()
              .byImage("moon.circle.fill".sysImg, for: .normal)
              .byImage("moon.circle.fill".sysImg, for: .selected)
              .onTap { sender in
                  sender.byToggleSelected()
                  guard let ws = UIApplication.shared.connectedScenes.first as? UIWindowScene,
                        let win = ws.windows.first else {
                      return
                  }
                  win.overrideUserInterfaceStyle =
                      (win.overrideUserInterfaceStyle == .dark) ? .light : .dark
              },
          UIButton.sys()
              .byImage("globe".sysImg, for: .normal)
              .byImage("globe".sysImg, for: .selected)
              .onTap { [weak self] sender in
                  guard let self else {
                      return
                  }
                  sender.byToggleSelected()
                  tableView.reloadData()
              }
      ]
  )
  ```

- 导航栏按钮事件默认用闭包表达。普通点按用 `.onTap`，追加点按用 `.onTapAppend`，普通长按用 `.onLongPress`，追加长按用 `.onLongPressAppend`。
- 事件闭包里先通过 `guard` 解包 `self`，失败时在独立行 `return`，再写业务逻辑；不要在按钮链式配置里塞过长业务代码，复杂逻辑下沉到独立方法。

### 6.1、<span id="icon-resources">图标资源规则</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 用户明确指定图标、图标名称或现有视觉样式时，严格按指定资源落地。未指定时，按[素材来源与本地打包](../frontend/fallback-and-assets.md#visual-asset-sources)区分格式查找与按钮实际动作匹配的图标。仅在用户指定或项目已有明确使用约定时复用 [**SF Symbols**](https://developer.apple.com/sf-symbols/)。图片保留来源与许可。
- Swift Demo 入口页面中，每个 cell 前的图标必须与当前入口内容及功能语义贴合，并保证同一页面内不重复。从 [**theSVG**](https://thesvg.org/) 或 [**iconfont**](https://www.iconfont.cn/) 获取的图标必须下载到本地并放入当前工程实际使用的 `*.xcassets`，禁止通过 URL 或其它方式远程引用。
- 新图标落地时，按当前项目资源体系放入 `Assets.xcassets`、自建 Pod 的 `Resource` / resource bundle 或既有图标目录，并同步 Xcode 文件引用、podspec 资源声明和 README / SwiftDoc 资源说明。
- 如果采用字体图标方式集成，要记录并统一维护图标名称、unicode / class 信息；业务代码里不要散落硬编码 codepoint，优先通过统一常量、枚举、模型或封装入口引用。


## 七、<span id="controller-organization">控制器组织方式</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `viewDidLoad` 只做主流程编排：导航栏配置、视图唤醒、数据绑定、首屏请求。不要把子视图创建、约束、事件、业务判断全部堆进去。
- 控制器统一继承 `BaseVC`。除非项目已有更具体的 Jobs 基类，否则不要直接继承 `UIViewController`。
- 控制器依次写导入区、类声明、懒加载属性、生命周期、导航栏配置、UI 装配、事件响应和业务方法。
- 视图创建、`byAddTo` 约束、`byVisible(YES)` 唤醒、`jobsSetupGKNav` 导航栏配置，应保持 Jobs 项目现有链式风格，除非用户明确要求切换成原生写法。


## 八、<span id="frontend-fallback">页面 API 回退、空态与远程图片</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 业务请求使用 [Swift 业务网络规范](../../../jobs-swift/SKILL.md#swift-networking)中的 JobsNetworking。
- 数据页面每次进入或刷新都请求真实 API；首屏可先画出本地样例让 UI 立即出现，成功时用服务端响应替换，失败 / 超时 / 解码失败时继续显示本地样例。写操作也先请求服务端，失败后在本地演示模型应用同一业务状态迁移，并清楚标注离线演示。用短且可配置的超时确保未部署服务时页面很快出现。
- 所有订单、搜索结果等动态列表都提供可见的无数据占位按钮和重新加载动作。复用 `JobsEmptyAuto.Config.defaultProvider()` 创建 UIButton 空态；`UITableView` / `UICollectionView` 使用 `.byEmptyButtonProvider { ... }` 和 `.byReloadEmptyViewAuto()` 自动评估，非表格布局按实际业务状态使用 Jobs UIButton provider 构造空态按钮。
- 用户明确要求运行时网络图片时，仍按[素材来源顺序](../frontend/fallback-and-assets.md#visual-asset-sources)选图。界面先呈现随包本地 Logo，再异步加载远端图片，失败时保留本地 Logo。UIImageView 优先使用 `jobs_setImage(_:fallback:)`；UIButton 使用本地 `byImage` 设置初始兜底，再通过 Jobs `JobsImageLoader` 更新成功下载的图片。
- README 要说明默认 API 地址、超时、服务端优先 / 本地假数据回退、空态入口、图片来源与本地兜底，以及无服务器时如何直接预览界面。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
