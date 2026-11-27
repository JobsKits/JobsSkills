# Jobs [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) GUI 实现规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、原生工程、控制器与 Demo](#oc-native-gui)
- [二、主工程图片资源](#application-images-and-placeholders)
- [三、控件工厂、状态、绘制与主题代理](#oc-gui-system-apis)
- [四、JobsOCDSL 的控件链式顺序](#dsl-call-order)
- [五、JobsMake + JobsOCDSL UI 创建](#ui-creation)
- [六、Masonry 强制布局与约束验收](#masonry-layout)
- [七、图标资源](#icon-resources)
- [八、iOS 文字与背景对比](#ios-theme-contrast)
- [九、列表刷新与数据源生命周期](#oc-list-lifecycle)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 修改 OC 新旧工程的界面时读取本附件。通用交互执行 [GUI 主规范](../../SKILL.md)，语言 DSL、所有权、Pod 与 CodeSnippets 同步执行 [OC 语言和本地 Pods 规范](../../../jobs-objective-c-pods/SKILL.md)。

## 一、<span id="oc-native-gui">原生工程、控制器与 Demo</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 从零启动或重建 OC 原生 iOS 项目时，读取[原生工程蓝本与专项要求](../../../jobs-software-project/软件项目开发与交付规范.md#ios-native-baseline)，以 OC 新工程为蓝本，优先复用 JobsByPods；布局用 Masonry，业务网络用 YTKNetwork 及蓝本 Jobs 封装。前端路线尚未确认或仍在需求补填阶段时，先按 [jobs-software-project](../../../jobs-software-project/SKILL.md)询问选型并生成留白／标红文档。普通局部修改不据此重建工程，其余 DSL、Podfile 和挂载细节继续按 [OC 语言和本地 Pods 规范](../../../jobs-objective-c-pods/SKILL.md)与 [Pod 工程规范](../../../jobs-podspec/SKILL.md) 执行。
- 控制器文件尤其不能顺手塞 model、cell、view、helper class。发现 `ViewController*.m`、`*VC.m`、`*Cell.m` 里混入独立类时，优先拆成独立的 `类名.h/.m`，并按真实职责放到同目录或 `Model` / `View` / `Cell` 子目录，再由调用方 `#import` 引用。
- 应用 Demo 统一放在主工程既有“业务逻辑 / 功能模块”下，功能目录使用 `Demo@功能名`；同一 Demo 内的控制器、模型、视图和辅助类继续按各自完整基名包装，不把 Demo 或其配套类散放在仓库根目录。OC 新旧工程的确切落点与已点名模块见[项目路径与同步映射](../../../jobs-objective-c-pods/项目路径与同步映射.md#oc-project-sync)。

- 生日表单按 [iOS 生日选择](../../SKILL.md#ios-birthday-picker) 使用 `BRPickerView` 的年月日滚轮。

## 二、<span id="application-images-and-placeholders">主工程图片资源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- OC 新旧主工程中，参与 App 打包的图片及其图片资源容器统一归入 `libs`；两侧实际目录按 [项目路径与同步映射](../../../jobs-objective-c-pods/项目路径与同步映射.md#oc-project-sync)定位。以新工程的目录名称和相对位置对齐老工程，先核对对应内容再移动，不复制覆盖已有改动；迁移须同步工程引用、构建配置、脚本、文档链接与图片加载路径，保留资源内容和名称。
- 主工程 `libs` 以外的图片仅可作为说明或设计参考显示在 Xcode 导航中，不得属于任何 target，也不得进入 `Resources`、`Copy Files` 或其它构建阶段；例如 `Demo@发帖功能/发帖.png`。检查须覆盖大小写不同的图片扩展名、图片资源容器、文件同步组自动成员，以及目录或 bundle 复制时间接带入的图片；不能只删除显式 `PBXBuildFile`。运行时确实使用的图片先迁入 `libs` 并同步调用方，不能为清零而删掉有效资源。
- 上述 `libs` 图片归档限制不适用于 Pod 自己的资源；Pod 仍按 `Core` / `Support` / `Resource` 和 podspec 资源声明管理，不移动或排除其合法资源。

## 三、<span id="oc-gui-system-apis">控件工厂、状态、绘制与主题代理</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 当前真实归属要分清：`jobsMakeView`、`jobsMakeLabel`、`jobsMakeImageView`、`jobsMakeTextField`、`jobsMakeCollectionView`、`jobsMakeScrollView` 等通用工厂位于 `JobsMakes`；`jobsMakeButton`、`UIButton.jobsInit()` 与 `jobsResetBtn*` 跨新旧按钮管线入口当前由 `JobsByOCPods` 的 `UIButton+SimplyMake` / `UIButton+UI` 承接，不得误写成 `JobsMakes` 已经导出按钮工厂。
- 值类型、路径、动画和静态构造同样受封装规则约束：字体走 `JobsOCDefs` 的 `UIFontSystemFontOfSize`、`UIFontSystemFontOfSizeAndWeight`、`UIFontWeight*Size`、`UIFontMonospaced*Size`；颜色走 `RGB_COLOR` / `RGBA_COLOR` / `jobsMakeCor2` 等当前封装；贝塞尔路径走 `jobsMakeBezierPath` 或 `UIBezierPath.byBezierPathWithRect/OvalInRect/CGPath/RoundedRect/RoundedCorners/ArcCenter`；视图动画与转场走 `UIView.jobsAnimate/jobsAnimateWithCompletion/jobsAnimateWithOptions/jobsAnimateWithSpring/jobsTransition/jobsTransitionFromViewToView`。调用方不得因这些 API 是类方法或值工厂就继续直调 [**UIKit**](https://developer.apple.com/documentation/uikit)。
- `JobsMakes` 当前还负责 `jobsMakeAction`、`jobsMakeMenu`、`jobsMakeMenuByConfiguration`、`jobsMakeContextMenuConfiguration`、`jobsMakeNib`、`jobsMakeBarButtonItemByTitle/ByImage/BySystemItem`、`jobsMakeImage` 等静态构造入口；空贝塞尔路径使用 `jobsMakeBezierPath(nil)`。新增或升级工厂时，以公开头真实签名为准，同时更新直接依赖、README 和 CodeSnippets。
- `UIButton+SimplyMake` / `UIButton+UI` / `UIButton+UIControlState` 在部分 Pod 的 `Support` 中仍有历史副本时，以 `JobsByOCPods/Core/UIKit/UIButton` 当前实现核对 API；canonical 新增、修正按钮 API 时，所有仍参与编译的 Support 副本必须同步并做接口 / 行为对齐，但调用方不得绕过聚合头直接引用私有 `Support`。轻量 Pod 若因循环依赖不能直接依赖 canonical、但已安全依赖 `JobsBaseUI`，可通过其公开聚合头使用 `jobsMakeBaseButton` 并继续用 `JobsOCDSL` 配置；若必须保留 `jobsResetBtn*` 的跨管线语义，则先下沉 / 统一导出封装再调用。不允许退回 `[UIButton new]`、`buttonWithType:`、`setTitle:`、`setImage:` 等系统 API。
- UIKit 状态和可见性也按属性所属层收口：`UIControl` / `UIButton` 使用 `bySelected(...)`、`byEnabled(...)`、`byHighlighted(...)`，选中态切换使用 `byToggleSelected()`，状态读取使用 `jobs_isSelected` / `jobs_isEnabled` / `jobs_isHighlighted` / `jobs_effectiveState`；`UIView` / `CALayer` 使用各自的 `byHidden(...)`。系统代理已存在 Jobs DSL 时统一走 `byDelegate(...)`，例如 `UINavigationController`。`UINavigationBarAppearance`、`UITabBarAppearance` 的公共底色能力统一复用父类 `UIBarAppearance.byBackgroundColor(...)`，不在子类或调用方重复裸赋值。
- UI Model 同样遵守 JobsModelDSL 规则，包括 `UIViewModel`、`UITextModel`、`UIButtonModel` 等大 Model / 子 Model。
- `UIAppearance` 返回的是消息转发代理，不是实际 UIKit 实例；禁止对 `UIButton.appearance`、`UITabBar.appearance` 等代理调用返回 Block 的 Category getter，例如 `UITabBar.appearance.byStandardAppearance(value)` 会在 `NSMethodSignature` / `forwardInvocation:` 链路把返回值解释错并崩溃。公开调用仍通过 `jobsApplyXxx(...)` 这类 Jobs Block 门面表达，门面内核必须向 appearance 代理发送真实系统 setter（如 `[UITabBar.appearance setStandardAppearance:value]`）；该内核属于系统代理固定 ABI 例外，不继续 Block 化。
- 需要连续修改同一对象的 frame 时，优先改用返回主对象的一次性入口，例如把 `view.resetOrigin(...).resetSize(...)` 收成 `view.byFrame(CGRectMake(...))`；确实没有等价组合语义时，分别执行终止动作，不能为了表面单链制造错误类型。
- `CAKeyframeAnimation`、`CAShapeLayer`、手势子类等多层继承对象同样执行“最具体类型在前”：先调用 `byValues/byCalculationMode`、`byPath`、`byDirection/byRotation` 等子类 DSL，再调用 `byKeyPath/byFrame` 等中间父类 DSL，最后调用 `byDuration/byDelegate/byTarget` 等更通用 DSL。自动合链脚本不得改变这一静态类型拓扑；编译命中类型降级后，要反扫所有同类链，不只修首个文件。
- 在本地 Pod 里写 `UITableView`、`UIButton`、`UITextField`、`UILabel` 等 JobsOCDSL 链时，编译通过不是唯一目标，还要检查链条类型是否中途被父类 DSL 降级。例如 `UITableView` 先调 `bySeparatorStyle`、`byDelegate`、`byDataSource`、`byShowsVerticalScrollIndicator` 等本层 / `UIScrollView` 层能力，再调 `byBgColor`、`addOn`、`byAdd` 等 `UIView` 层能力；不要把父类 DSL 插在中间导致后续子类 DSL 失效。
- 编译报告 `Property 'xxx' not found on object of type '__kindof UIView *'` 或 `'__kindof UIControl *'` 时，依照下节顺序查找首个类型降级点。
- UI 代码片段修改后反扫 OC 新旧工程应用层。重点查 `rowHeight =`、`contentInset =`、`scrollIndicatorInsets =`、`backgroundColor =`、`delegate =`、`dataSource =` 等已覆盖写法。Jobs 自维护的主工程与本地 Pod 调用方改用链式入口，外援 `Pods/`、`ManualByOCPods@Pods/` 和第三方源码排除。
- GUI DSL 示例中，每个标题、颜色、字体、图片、内边距、状态及动作独立成行，只有确需表达非默认状态（如 `UIControlStateSelected`、`UIControlStateDisabled`、`UIControlStateHighlighted`）才追加状态参数。
- 在控件链使用 `byTitleLabel(...)`、`byLayer(...)`、`byButtonBlock(...)` 等父子 Block DSL 处理子对象。界面模型用 `byTextModelBlock(...)` / `bySubTextModelBlock(...)` 保持父级主链。
- 控件 DSL 进入真实所有者：UIKit 公共属性进入 `JobsOCDSL` 对应具体类型或 `JobsSystemAPIDSLSupplement`。FDF、ZFPlayer、JXPager、TFPopup 等扩展属性进入各自 Jobs 自建 Extra / 分类，应用私有属性进入应用类型。不得将 FDF / JXPager / 通用 `UIViewController` 属性塞进 `JobsSuspend`。
- 点语法链中间步的 Block 返回类型必须保持当前真实接收者类型；例如 `SZTextView` 调用返回 `UITextView *` 的父类 DSL 后，会丢失 `byPlaceholderColor` 等子类 API。出现此类链条降级时，应在真实子类拥有者的 DSL 中补同名、返回子类 `Self` 的入口，并保持一镜到底；不得通过拆链、重复书写主接收者或把子类专属 DSL 塞进无关 Category 来绕过类型错误。
- `mj_header`、`mj_footer`、可选 delegate / view / layer 等可能为空，先保存为有静态类型的局部变量并判空，再执行 Block DSL。空接收者的调用语义按 [OC Block 迁移规范](../../../jobs-objective-c-pods/SKILL.md#functional-block-apis)处理。

  ```objc
  button
      .jobsResetBtnImage(normalMenuImage)
      .selectedStateImageBy(activeMenuImage)
      .imageForStateBy(activeMenuImage, UIControlStateSelected | UIControlStateHighlighted)
      .byLayer(^(__kindof CALayer *layer) {
          layer
              .byShadowOpacity(0)
              .byShadowRadius(0)
              .byShadowOffset(CGSizeZero);
      })
      .bySize(CGSizeMake(32, 32));
  ```

- 主题颜色入口需要保留调用契约时，按 [Block 门面公约](../../../jobs-objective-c-pods/SKILL.md)保持调用顺序。

  ```objc
  -(jobsByCorBlock _Nonnull)jobsTheme_setTextColor{
      @jobs_weakify(self)
      return ^(UIColor *_Nullable cor) {
          @jobs_strongify(self)
          /// 原 jobsTheme_setTextColor: 方法体保持原顺序迁入这里
      };
  }
  ```

## 四、<span id="dsl-call-order">`JobsOCDSL` 的控件链式顺序</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) 侧新增或迁移 `JobsOCDSL` 链式方法时，公共属性只放在父类 DSL，子类特有属性只放在子类 DSL，不要为了调用方便在子类重复定义父类能力。
- 调用链必须优先调用本层类型 DSL，再逐层调用父类 DSL。例如 `UIButton` 先完成 `jobsResetBtn*`、状态图片、事件等按钮能力，再调用 `UIControl.bySelected/byEnabled`，最后调用 `UIView` 层装配能力；`UITextField` 先完成 `byPlaceholder`、`byReturnKeyType` 等输入框能力，再调用 `UIControl` / `UIView` 能力；`UITableViewCell` 先完成 `byTextLabel`、`byContentView` 等 cell 能力，再调用 `UIView.byBgColor`。`UILabel` 同理，先调用 `byText`、`byFont`、`byTextAlignment`、`byNumberOfLines`，最后再调用 `UIView` 层的 `byBgColor`、`byCornerRadius` 或 [**Masonry**](https://github.com/SnapKit/Masonry) 层的 `byAddTo`、`byMakeConstraints`、`byUpdateConstraints`、`byRemakeConstraints`。
- 原因是父类 DSL 返回值通常会收口成 `UIView` / 父类类型；如果先调父类 DSL，后面就可能丢失 `UILabel`、`UIButton`、`UITextField` 等子类本层的点语法能力。
- 对齐 <u>[**Swift**](https://www.swift.org/)</u> 项目里的 [**SnapKit**](https://github.com/SnapKit/SnapKit) DSL 时，OC 侧使用 [**Masonry**](https://github.com/SnapKit/Masonry) 在 `JobsOCDSL/Core/ThirdParty/Masonry` 下补公共链式入口。旧 Pod 私有的 `byAdd`、`setMasonryBy`、网格算法、动画算法不要直接搬进公共 DSL，除非先拆掉业务和历史耦合。

  ```objc
  UILabel *label = jobsMakeLabel(^(__kindof UILabel * _Nullable label) {
      label
          .byText(@"Demo")
          .byFont(UIFontSystemFontOfSize(16))
          .byTextAlignment(NSTextAlignmentCenter)
          .byNumberOfLines(1)
          .byAddTo(self.view, ^(MASConstraintMaker *make) {
              make.center.equalTo(self.view);
              make.size.mas_equalTo(CGSizeMake(JobsWidth(200), JobsWidth(20)));
          });
  });
  ```


## 五、<span id="ui-creation">`JobsMake` + `JobsOCDSL` UI 创建</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- UI 创建统一优先使用真实归属下的 `jobsMakeXXX` 形成创建 Block：`JobsMakes@Pods/JobsMakes.h` 提供 `jobsMakeView`、`jobsMakeLabel`、`jobsMakeImageView`、`jobsMakeTextView`、`jobsMakeTextField`、`jobsMakeCollectionView`、`jobsMakeScrollView`、`jobsMakeStackView`、`jobsMakeSwitch`、`jobsMakeSlider`、`jobsMakeProgressView`、`jobsMakeSegmentedControl`、`jobsMakeContextualAction`、`jobsMakeSwipeActionsConfiguration` 等；按钮的 `jobsMakeButton` 与表格的 `jobsMakeTableViewByPlain/Grouped/InsetGrouped` 当前由 `JobsByOCPods` 对应分类提供。不要因为名字都以 `jobsMake` 开头就误判所属 Pod。创建入口只负责创建对象和提供闭包，不在里面扩展业务配置。
- 业务配置对象的工厂留在业务能力自己的 Pod：`jobsMakeOCKeyboardConfig` 归 `JobsOCKeyboardMgr` 的 `JobsOCKeyboardConfig` 公共头导出，`JobsMakes` 不得为它反向依赖 `JobsOCKeyboardMgr`。发现 `基础 DSL -> JobsMakes -> 业务 Pod -> 基础 DSL` 这类环时，优先把工厂迁回模型 / 业务 Pod 的真实归属并更新调用方直接依赖，不以搜索路径或暂留裸 API 掩盖循环。
- UIButton 常态标题、标题色、字体、图片、背景图、背景色、圆角和图文间距优先使用 `jobsResetBtnTitle`、`jobsResetBtnTitleCor`、`jobsResetBtnTitleFont`、`jobsResetBtnImage`、`jobsResetBtnBgImage`、`jobsResetBtnBgCor`、`jobsResetBtnCornerRadiusValue`、`jobsResetImagePlacement_Padding`，让新旧管线在封装内部收口。高亮、选中、禁用状态确实需要不同资源时，使用当前实现已提供的 `highlightedStateImageBy(...)`、`selectedStateImageBy(...)`、`disabledStateImageBy(...)` 等 state-specific Jobs API。任意状态及 `UIControlStateSelected | UIControlStateHighlighted` 这类组合态，按资源类型使用 `titleForStateBy`、`attributedTitleForStateBy`、`titleColorForStateBy`、`titleShadowColorForStateBy`、`imageForStateBy`、`backgroundImageForStateBy`、`preferredSymbolConfigurationForStateBy`；复制 / 查询状态资源时使用对应 `titleByState`、`attributedTitleByState`、`titleColorByState`、`titleShadowColorByState`、`imageByState`、`backgroundImageByState`、`preferredSymbolConfigurationByState`，不用常态 API 抹平状态语义，也不退回系统 setter / getter。
- 按钮向外透露的主标题、副标题、前景图和无障碍文案必须与“此刻再次点击会执行的动作”一一对应，不能只描述当前状态或长期挂一个模糊图标。按钮行为因选中态、展开 / 收起、开始 / 停止、明 / 暗主题等状态发生切换时，必须在同一状态变更链路同步刷新全部对外表述；例如当前为明亮主题且下一次点击会切到黑夜，应显示“切换为黑夜”和对应图标，菜单展开后则应改为“收起操作”而不是继续显示“展开操作”。
- OC 新、老工程中单一功能 Demo 页的导航栏右上角最多显示一个业务触发入口。只有一项业务动作时可直接执行，多项业务动作使用与 Demo 总入口一致的下拉列表，入口文案／图标随下一次点击动作和菜单展开状态更新。聚合功能的 Demo 总面板按[主题与语言规则](../../SKILL.md#theme-and-language)设置切换入口。
- 独立设置页按[设置页交互](../../SKILL.md#settings-page-controls)跳过公共导航的右侧快捷入口注入，主题行复用全局模式的切换链路。
- `UIButton` 虽继承自 `UIView`，但按钮可见背景和圆角必须按独立管线处理：调用方不使用 `UIView.byBgColor`、`UIView.byCornerRadius` 或直接操作 `button.layer` 作为按钮背景 / 圆角的最终实现，统一调用 `jobsResetBtnBgCor`、`jobsResetBtnCornerRadiusValue` 等 `UIButton` 专用 Jobs API。封装内部在 iOS 16+ 写入 `UIButtonConfiguration.background.backgroundColor` / `cornerRadius`，旧系统再回退传统按钮 / Layer 管线；依赖动态高度的胶囊按钮先按设计默认高度设置初始圆角，再在真实布局完成后校准，不能等定时器或后续事件才首次圆角化。
- `UISegmentedControl` 创建走 `jobsMakeSegmentedControl(items, block)`，写入选中项走 `bySelectedSegmentIndex(...)`，读取走 `jobs_selectedSegmentIndex`；`UISwitch` 写入 / 读取状态使用 `byOn(...)` / `jobs_isOn`；Auto Layout 开关使用 `UIView.byTranslatesAutoresizingMaskIntoConstraints(...)`。`UIStackView`、`UISwitch`、`UIContextualAction`、`UISwipeActionsConfiguration` 分别使用当前类型 DSL，不再在上层散落系统属性赋值。
- UI 子视图默认使用懒加载 getter 创建和配置。不要在 `setupSubviews`、`viewDidLoad`、`init` 或某个大方法里连续 `UIView.new` / `UILabel.new` / `UIImageView.new` / `UITableView alloc init...` 再散落赋值、添加和约束。`setupSubviews` 只负责触发懒加载、添加层级、部署约束或做极少量编排。
- 凡是创建后会进入页面视图层级、绑定约束 / 事件 / 代理、参与页面生命周期，或未来可能被刷新、显隐、换肤、重配的 UI / 交互对象，都必须在类扩展中用 `Prop_strong()` 等属性保留引用，并由对应懒加载 getter 负责创建。禁止仅因为当前方法最后 `return` 了对象，就把 `UIScrollView *scrollView`、`UIStackView *stackView`、`UIButton *button` 等长期 UI 留成方法局部变量；页面装配方法只消费 `self.xxx` / `_xxx`。
- 固定唯一对象使用语义明确的单一属性；按数据重复生成的行、按钮、StackView、ScrollView 等使用带元素类型的 `NSMutableArray` / `NSArray` / `NSMutableDictionary` 属性统一持有。动态重建时先移除旧视图并清理集合，再创建并立即写入持有集合，保证每个已展示对象都能从所属类取回引用，不能用“数量不固定”作为不留引用的理由。
- 属性化改造必须覆盖 OC 新工程和 OC 老工程中 Jobs 自维护代码的同类写法；重点反扫 `viewDidLoad`、`loadView`、`setup*`、`build*`、`make*`、`configure*` 以及返回 UI 对象的辅助方法。只排除系统 / 框架回调已经传入且生命周期由复用机制管理的对象、Jobs 工厂 / DSL 底层为完成封装而创建的临时对象，以及不会进入视图层级也不存在后续修改语义的纯计算临时值。
- 懒加载 getter 内部必须用 `JobsMake` + `JobsOCDSL` / `JobsModelDSL` 收口：创建、基础属性、事件、进入父视图、Masonry 约束通过链式写法完成。当前类型缺 DSL 时先补封装，不回退到 `_view = UIView.new; _view.xxx = ...; [parent addSubview:_view];` 这种散落写法。
- 需要保存约束对象时，可以在懒加载 getter 的 `byAdd` / `byOn` / `mas_makeConstraints` block 中赋值给 ivar，例如保存高度约束；但对象本身仍应由 getter 负责创建，不把整棵 UI 树塞进一个方法。
- `JobsMake` 的 Block 内部，属性赋值使用 `JobsOCDSL` / `JobsModelDSL` 点语法链式配置；不要回退成散落的 `label.text = ...`、`view.backgroundColor = ...`。目标属性没有 DSL 时先在属性所属类型补齐，不在调用方留“临时裸写法”。
- UI 装配顺序固定为：先当前类本层 DSL，再父类 DSL，再进入 `UIView+DSL` / `Masonry+DSL` 的装配入口。当前 `UIView+MasonryDSL` 的 `byAddTo(superview, makeBlock)` 是“加父视图 + 首次约束”的组合入口；如果后续拆成独立 `UIView+DSL` 加父视图入口，也必须保证加载到父视图早于 [**Masonry**](https://github.com/SnapKit/Masonry) 约束。
- 能拆开的动作就拆开表达：优先写 `addOn(...).byAdd(...)`，把“进父视图”和“布约束”作为两个明确步骤；`byAddTo(...)` 只保留兼容，不作为默认新增写法。
- 如果某些效果依赖真实 `frame`，例如渐变层、圆角路径、局部切角、阴影路径、动画初始位置等，可以放在 `byAddTo` + [**Masonry**](https://github.com/SnapKit/Masonry) + `layoutIfNeeded` 之后执行；因此“加父视图和约束”通常靠后，但不一定是整个链条的最后一步。
- 只要当前类型已经有 DSL，就不要回退成裸赋值写法；例如 `layer.path = ...`、`borderLayer.strokeColor = ...`、`label.font = ...` 这类语句，在对应层已经有 `byPath(...)`、`byStrokeColor(...)`、`byFont(...)` 时，必须改成链式调用。缺 DSL 就补到属性所属层，不把子类属性错误地下沉到父类 DSL。
- 链式 Block 内部不要夹无意义空行；同一段配置连续写完，除非有明确语义分组，否则不要靠空行制造视觉停顿。
- `UIView+DSL` 负责“进入父视图”这类视图动作，`Masonry+DSL` 负责“部署约束”这类布局动作。二者职责不要混写：不要在普通属性 DSL 里偷偷添加父视图，也不要在 [**Masonry**](https://github.com/SnapKit/Masonry) DSL 里写业务属性。
- `UITableView` / `UICollectionView` 后续免协议 Block 化封装要对照 <u>[**Swift**](https://www.swift.org/)</u> 侧 `JobsSwiftDSL`：优先支持 `byTarget`、`numberOfRowsInSection` / `numberOfItemsInSection`、`cellForRowAt` / `cellForItemAt`、`didSelect...` 等常用入口；协议代理仍可保留，Block 配置作为常用页面的轻量写法。
- 写文档和示例时，必须体现这个统一模型：`JobsMake` 创建对象，`JobsOCDSL` / `JobsModelDSL` 配属性，`UIView+DSL` 添加父视图，[**Masonry**](https://github.com/SnapKit/Masonry) DSL 部署约束，frame 依赖效果在约束刷新之后处理。


## 六、<span id="masonry-layout">[**Masonry**](https://github.com/SnapKit/Masonry) 强制布局与约束验收</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- OC 新项目、OC 老项目中 Jobs 自己维护的 UI 布局统一使用 [**Masonry**](https://github.com/SnapKit/Masonry)，覆盖主工程和 Jobs 自建本地 Pods；继续排除 `Pods/`、`JobsByPods/ManualByOCPods@Pods/`、生成代码和确认的外援第三方源码。
- Jobs 自维护代码禁止直接使用系统 `NSLayoutConstraint` 体系，包括但不限于创建 `NSLayoutConstraint` 对象、`activateConstraints:` / `deactivateConstraints:`、`constraintsWithVisualFormat:`、`constraintWithItem:`，以及 `NSLayoutAnchor` / `NSLayoutXAxisAnchor` / `NSLayoutYAxisAnchor` / `NSLayoutDimension` 等 Anchor API。不得把系统约束封装进 Jobs DSL 后继续使用；底层和调用方都必须收口到 Masonry。
- 新增、迁移或修改布局时，首次约束使用 `mas_makeConstraints` / `byAdd` / `byMakeConstraints`，常量更新使用保存的 `MASConstraint` 或 `mas_updateConstraints` / `byUpdateConstraints`，结构变化才使用 `mas_remakeConstraints` / `byRemakeConstraints`。需要真实 `frame` 的绘制、动画或路径计算只能在 Masonry 布局完成后读取，不能用 `frame` 计算代替约束。
- 每次触碰 OC UI / 布局代码后，必须在 OC 新、老项目的 Jobs 自维护范围反扫 `NSLayoutConstraint`、`NSLayoutAnchor`、`constraintWithItem:`、`constraintsWithVisualFormat:`、`activateConstraints:` 和 `deactivateConstraints:`；命中项目代码就改为 Masonry，不能只修本轮文件。若命中外援 / 生成代码，只记录排除原因，不修改上游源码。
- 新写或修改 UI 后，必须检查控制台 `Unable to simultaneously satisfy constraints`、`UIView-Encapsulated-Layout-*` 和 `UITableViewAlertForLayoutOutsideViewHierarchy`。按日志里的视图类型、约束地址和创建代码定位来源；禁止删除已成立的业务约束、吞日志或用异常捕获伪装无警告。
- `UITableViewCell` / `UICollectionViewCell` 测量时可能临时获得 `44` 或 `0` 的系统封装高度。固定头部、上下边距、折叠内容等只在真实行高下成立时，保留原数值，把其中可压缩的一条写成 `.priority(999)`；真实高度阶段视觉不变，临时阶段不与系统 `UIView-Encapsulated-Layout-Height` 硬冲突。
- 折叠容器禁止同时以必选优先级声明“高度为 `0`”和“上下均有正间距”。保存高度约束并把零高度或非关键底边设为 `999`，展开时只 `setOffset:` / `mas_updateConstraints`，不要重复 `mas_makeConstraints`。
- 视图或 TableView 尚未挂到 `window` 时，不调用 `layoutIfNeeded`、`beginUpdates/endUpdates` 或仅为刷新主题执行 `reloadData`。初始化只准备数据；强制布局用 `self.window` / `view.window` 守卫，或延后到 `viewDidAppear:` / `didMoveToWindow`。
- 首次创建用 `mas_makeConstraints` / `byAdd`，仅常量变化用保存约束或 `mas_updateConstraints`，结构变化才用 `mas_remakeConstraints`。禁止在 cell 复用、配置和 `layoutSubviews` 中重复叠加同义约束。
- 导航控制器、TabBar 子控制器和 titleView 在根窗口仍为 `0×0` 时，不主动触发布局。先完成 `window.rootViewController` 与 `makeKeyAndVisible`，再刷新依赖真实宽高、安全区或导航栏边距的 UI。

  ```objc
  _titleLab = jobsMakeLabel(^(__kindof UILabel * _Nullable label) {
      label
          .byText(@"标题")
          .byFont(UIFontWeightBoldSize(16))
          .byTextAlignment(NSTextAlignmentCenter)
          .byNumberOfLines(1)
          .byBgColor(JobsClearColor)
          .byAddTo(self.contentView, ^(MASConstraintMaker *make) {
              make.edges.equalTo(self.contentView).insets(UIEdgeInsetsMake(8, 12, 8, 12));
          });
  });
  ```


## 七、<span id="icon-resources">图标资源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 用户明确指定图标、图标名称或现有视觉样式时，严格按指定资源落地；用户没有特别指定时，必须先到[**阿里巴巴矢量图标库 iconfont**](https://www.iconfont.cn/)按按钮实际触发行为查找语义匹配的图标。[**iconfont**](https://www.iconfont.cn/) 无合适素材时，按 [GUI 素材来源规则](../../SKILL.md)继续选择可追溯素材。仅在用户指定或项目已有明确使用约定时复用 [**SF Symbols**](https://developer.apple.com/sf-symbols/)。图片保留来源与许可。
- OC 新、老项目的 Demo 入口页面中，每个 cell 前的图标必须与当前入口内容及功能语义贴合，并保证同一页面内不重复；来自 [**iconfont**](https://www.iconfont.cn/) 的图标必须下载到本地并放入当前工程实际使用的 `*.xcassets`，禁止通过 URL 或其它方式远程引用。
- 新图标落地时，按当前项目资源体系放入 `Assets.xcassets`、自建 Pod 的 `Resource` / resource bundle 或既有图标目录，并同步 Xcode 文件引用、podspec 资源声明和 README 资源说明。
- 如果采用字体图标方式集成，要记录并统一维护图标名称、unicode / class 信息；业务代码里不要散落硬编码 codepoint，优先通过统一常量、枚举、模型或封装入口引用。


## 八、<span id="ios-theme-contrast">iOS 文字与背景对比</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 新建、绘制、复刻或修改 OC iOS 页面、主题色及文字样式时，必须读取并执行 [iOS 主题对比共同规范](../ios-theme-contrast.md)；OC 新工程的主工程 / Jobs 自维护 UI Pod 与 OC 老工程的对应集成代码执行同一标准。
- 通过 OC 既有主题中心、语义色和 Jobs DSL 成对配置前景 / 背景，复用公共导航与控件刷新管线；不另建脱离宿主的局部主题状态。主题更新后重新生成富文本、`CGColor` 与已解析的按钮配置颜色，核对常态、选中、高亮、禁用及组合态；公共绑定修复继续遵守源码所有权边界。


## 九、<span id="oc-list-lifecycle">列表刷新与数据源生命周期</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Demo 分类或主工程分类不要把试验能力全局污染到所有基础控件。尤其是 `UITableView` / `UICollectionView` 的 `reloadData` swizzle，禁止在分类 `+initialize` 里用 `self` 做交换；要么显式 opt-in，要么在 `+load` 中固定基类并 `dispatch_once` 交换一次，且默认状态必须 no-op。否则新 Pod 的普通 table 也会被 Demo 分类截获，出现点击进入二级页后崩溃、野指针或空数据视图误插入。
- `reloadData` swizzle 必须考虑重入保护。`UITableView` / `UICollectionView` 原始 `reloadData` 可能在 `layoutSubviews`、索引刷新、约束更新或第三方刷新回调里再次触发 `reloadData`；如果 swizzle 方法里直接 `[self jobsReloadData]` 而没有 associated flag 防重入，容易形成 `reloadData -> jobsReloadData -> layoutSubviews -> reloadData` 的递归，最终 `EXC_BAD_ACCESS` 或栈溢出。
- `UITableViewDataSource` / `UITableViewDelegate` 回调里不要为了比较来源而调用 `self.tableView` 这类懒加载 getter。尤其是在懒加载闭包中刚创建 table、尚未赋值给 ivar 时，系统可能立即回调 `sectionIndexTitlesForTableView:`、`heightForHeaderInSection:` 等方法；这时再进 getter 会重复创建 table。应使用 `_tableView` 这类 ivar 做身份比较，避免懒加载重入。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
