---
name: jobs-gui
description: 处理任何图形界面或前端任务时使用。覆盖桌面、手机／平板、Web／H5、小程序的需求、视觉、控件、交互、动效、平台实现、测试和成品交付。Jobs 自有界面规范唯一入口。纯命令行、无界面脚本和纯后端归对应专项。
---

# Jobs GUI 规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、主题与语言](#theme-and-language)
  - [1.1、独立设置页](#settings-page-controls)
- [二、锚定触发控件的下拉](#dropdown-control-layout)
- [三、PC 桌面](#desktop)
- [四、手机与平板](#mobile)
  - [4.1、iOS 生日选择](#ios-birthday-picker)
- [五、源码、成品与验收](#delivery)
- [六、按任务读取界面专项](#gui-reference-routing)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本 Skill 是 Jobs 自有界面规则的唯一入口。先按目标端和任务命中以下附件，再复用已有项目的界面、状态、翻译与组件。配套语言、脚本、构建或工程 Skill 提供非界面技术规范，外源指导用于补充设计与评审。

## 一、<span id="theme-and-language">主题与语言</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 独立官网按[官网主题与语言](../jobs-software-project/官网开发与验收规范.md#website-language)提供两个入口，包含只介绍一个组件的子站。应用内的「主题」与「语言」切换入口只设在聚合多项独立功能的 GUI 面板。单一功能面板（如右键菜单「创建快捷入口」）只读沿用宿主或同产品的偏好，缺省时跟随系统，仅提供完成当前任务所需的操作。一个任务包含多个步骤、选项或按钮，仍按同一功能处理。
- 聚合功能面板在主界面右上角并排提供「主题」与「语言」两个可辨识的切换入口。测量实际字体下的最长翻译与选项，在最窄支持窗口保持同一行。可优先压缩同排的次要状态或收纳业务动作，保持两入口可直接操作。使用短标签或图标时，补齐本地化无障碍名称。下级页面遵循项目已确认的导航规则。
- <span id="theme-by-platform">**按交付平台确定主题选项。**</span> 官网、Web／H5、手机、平板、小程序等非桌面软件只提供「白天」「黑夜」「跟随系统」三项。仅 [**MacOS**](https://www.apple.com/macos/)／PC 桌面软件增加第四项「液态玻璃」。桌面软件的官网在电脑浏览器中打开也执行[网页三项主题规则](./references/frontend/references/web-patterns.md#web-theme-modes)。
- 菜单、循环切换、偏好恢复和状态更新共用本端支持的模式。持久化所选模式，保留已有合法偏好。非桌面端读到旧的液态玻璃偏好时按跟随系统处理，不覆盖桌面软件的偏好。跟随系统实时响应系统明暗变化，白天和黑夜固定为所选外观。
- 白天和黑夜分别配对背景、文字、边框、选中、禁用及语义色。覆盖按钮、下拉弹层、表格单元格、横纵表头、左上角按钮、滚动条、提示、弹窗和颜色图例。减少透明度或高对比度时优先保证文字、焦点与状态对比，必要时使用不透明背景。终端与长日志使用可读的明暗底色。
- <span id="semantic-theme-colors">主题色以稳定的语义名供页面取用。</span> 在宿主已有色表或主题资源内集中维护明暗配对。多个场景确实共享语义时复用同一项；品牌标识、二维码和内容固有色按用途保留。设置只写一次偏好，通过既有通知或响应式主题入口驱动已打开及新建界面。系统外观以窗口或组件的有效环境为准。对已解析的图层色、位图及绘制缓存做局部刷新，验证连续切换时当前页面、输入和选中状态仍在。
- 语言完整覆盖简体中文、繁体中文、藏文、英文、日文、法文、西班牙文、德文、俄文、韩文及跟随系统。跟随系统优先读取平台的用户语言偏好，按有序候选匹配完整区域／文字变体及支持的基础语言，明确选择回退语言。重启后恢复用户选择。跟随系统时，平台支持语言变更通知的界面应在收到通知后刷新翻译。验收包含系统为中文的场景、藏文字体回退和金额／日期格式。
- 语言下拉的每个具体语言选项在名称前显示国旗，按该语言群体主要分布的代表性国家选取，并保留语言自称及读屏名称。简体中文、繁体中文与藏文都使用中国国旗，各自保留独立选项。旗帜以项目本地资源统一呈现。「跟随系统」可使用地球等通用图标。
- 本地化菜单、弹窗、状态栏／托盘、计数、提示和无障碍名称。品牌、真实文件名／路径和后台诊断原文原样保留。切换主题或语言时保留当前选区、页面与业务任务。

### 1.1、<span id="settings-page-controls">独立设置页</span>

- 设置页导航栏右上角留空。公共导航、工具栏和应用外壳在设置页跳过快捷设置入口的注入，页面内的设置项集中承载各项操作。
- 「主题切换」整行显示当前模式。每次点按或辅助功能激活，按[本端支持的选项](#theme-by-platform)原有顺序直接切换至下一项，末项回到首项。沿用全局主题状态与持久化，立即更新当前值和生效外观，全程留在设置页。
- 从正常入口进入设置后，核对右上角留空，逐次点按验证完整循环、当前值、立即生效和重启恢复，并确认点击过程中没有弹窗、选单或页面跳转。

## 二、<span id="dropdown-control-layout">锚定触发控件的下拉</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 下拉列表的顶部从触发控件底部开始，并用同一坐标系定位。展开时只出现一份列表和一层选中反馈。保留边缘间距，以下方可用工作区限制列表高度，长列表面内滚动。检查触发控件在滚动容器、窗口边缘、不同缩放和多显示器上的实际位置。用户明确指定的原生选择面板（如滚轮或底部面板）按指定交互执行。
- 主题与语言的下拉均从各自触发按钮底边以卷帘方式展开、收起。展开时固定面板上缘，可见区域向下延伸。收起时上缘仍固定，底缘向上回收至按钮下方。用同一面板完成两个方向的动效，切换两组选择器时只显示一份面板。验收分别观察两组面板的展开、收起过程及切换时的层数。
- 正文和箭头各有空间。左到右布局中，箭头与右边框保持留白、垂直居中，正文预留箭头宽度和图文间距。宽高按字号、内容、同排密度和鼠标／触控场景适配。按目标主题检查正文、箭头、背景、边框、悬停、焦点、选中与禁用状态。
- 保留标签、读屏名称、键盘展开／选择／退出、值与禁用语义。网页原生选择器优先复用项目已验证的样式。需要装饰箭头时保留真实 `select`，装饰层透传点击且独立于焦点。原生 App 与小程序按各平台控件语义实现。若系统弹出方式无法满足定位，再使用具备等价键盘、表单和无障碍语义的单层实现。按最窄宽度、最长文案、字体放大和主题切换后实点菜单，测量弹层与控件的相对位置并验证取值。

## 三、<span id="desktop">PC 桌面</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- <span id="desktop-single-instance"></span>同一独立桌面面板在当前用户的桌面会话内只运行一个实例。重复打开时复用原窗口，后台、最小化和任务执行中同样适用。不同面板可并行运行。
- 桌面 App 主窗口的标题栏与关闭／最小化／最大化控件同栏显示程序标题。验收成品时查看系统窗框，必要时同时检查窗口无障碍标题与真实可见的标题文字。
- 桌面软件的液态玻璃实时跟随系统明暗变化，优先采用宿主原生材质，旧平台可用受支持的毛玻璃或实色。验收四项主题、明暗切换、减少透明度与高对比度下的回退。
- 内嵌运行终端提供白天浅底深字、黑夜深底浅字两套配色。正文、提示、成功、警告、错误和阶段标题对实际背景的对比度至少 4.5:1。主题、系统外观或高对比度变化时同步重绘已有文字及新输出，保留原文、选区、浏览位置和运行任务。
- 内嵌运行终端右键菜单依次为「全选」「删除」「复制」。有可选内容时可全选，有有效选中文字才启用删除与复制。删除作用于选中的显示内容。按日志条目删除时明确提示作用范围。复制使用纯文本，原始日志文件与运行任务独立处理。检查无选区、部分选中、全选、菜单弹出后选区是否保留，以及切换主题后原日志和新日志是否都易读。
- 安装／卸载管理面板另按[专用面板基准](./references/shell/安装卸载管理面板基准.md)处理执行、进度、后台驻留、持久日志和清理。

## 四、<span id="mobile">手机与平板</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 手机与平板都按移动端处理。聚合功能面板的主题与语言入口放在应用顶栏的右侧，适配安全区、横竖屏、平板分屏和系统字体放大。控件点按区域及弹层适配触控，考虑系统返回、辅助操作与软键盘占用空间。原生应用使用平台导航标题。
- [**iOS**](https://developer.apple.com/ios/) 页面另读 [iOS 主题对比共同规范](./references/ios-theme-contrast.md)，实际实现沿用 [Swift](./references/platforms/swift.md)、[Objective-C](./references/platforms/objective-c.md)或 [Flutter](./references/platforms/flutter.md)的平台实现要求。内嵌终端若支持长按，以同样的文本选择和动作状态适配触控。

### 4.1、<span id="ios-birthday-picker">iOS 生日选择</span>

- 所有 iOS 生日选择入口统一使用封装的年月日滚轮 PickerView。Objective-C 新旧工程接入 `BRPickerView`，Swift UIKit 和 SwiftUI 接入 `BRPickerViewSwift`。已有生日时以当前值打开，确认后才更新，取消时保留原值。验收从真实表单点开生日，检查初始日期、确认及取消后的显示。

## 五、<span id="delivery">源码、成品与验收</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 在 JobsProds 创建或维护可点击原型时，按[原型目录隐藏规则](../jobs-software-project/软件项目开发与交付规范.md#jobsprods-hidden-ui)将产品及各分期的原型目录统一命名为 `.UI/`，交付前核对点号前缀、实际入口、工程引用和资源。
- <span id="ui-frontend-parity">**UI 原型与各端前端代码平行维护。**</span>按需求或页面编号，在[前端评审表](./references/project-delivery/前端需求与评审模板.md#frontend)或已有资产盘点中关联同一产品的原型入口（如 `.UI/`）、各端页面及源码位置。只有原型时，列出目标端并标明未开发，按已确认的实施顺序编写正式代码，首次实现时逐项对齐。
  - 原型或任一前端新增、修改、删除或修复功能时，在同一任务内同步修改对应原型和其余适用端。核对入口、布局、控件、交互、文案与翻译、主题、素材、权限、默认值、持久化和异常恢复。按平台与角色保留合理差异，注明原因和对应操作。多端共用实现时检查每端实际引用。
  - 同步更新用例和说明，沿同一操作路径分别验证原型与各端，在盘点中记录各自证据、差异和未验项。原型演示数据与正式业务隔离，原型走查不能替代真实接口、设备或业务验收。
- GUI 同时交付完整可修改源码（界面、业务、资源、翻译和必要配置）、工程／可复现构建或运行入口、最终可运行成品。用户指定原生工程时交付可编辑、可编译运行的实际 App target。解释型工具交付含完整运行资源、启动入口及运行条件的分发包，准确标注原生或解释型成品。
- 安装／卸载面板的源码与成品集中在同一功能文件夹，外层仅放纯转发快捷入口，按[面板目录与快捷入口合同](./references/shell/安装卸载管理面板基准.md#panel-source-product-layout)维护。
- GUI 修改后重建并核验成品。README、上级导航与项目资产盘点对应源码、入口和实际成品，记录构建来源、版本／摘要和验证范围。已有成品找不到源码时查本地仓库、原任务和可验证来源，保留既有产物并说明溯源状态。
- 通过实际运行入口验收窗口、菜单展开、系统外观、重启恢复及平台特有控件。聚合功能面板实测主题与语言切换。单一功能面板核对两个切换入口均已省略。验证交付目录整体复制／改名后能从无关工作目录启动。分别记录源码实现、构建、成品启动、目标平台实机验证，并同步资产盘点的入口、行为、默认值、持久化、生命周期、源码和差异。

## 六、<span id="gui-reference-routing">按任务读取界面专项</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

| 命中场景 | 必读附件 |
| --- | --- |
| 模糊需求、竞品或只抽取部分功能，梳理页面、交互状态和业务闭环 | [前端体验工作流](./references/frontend/experience.md)，按其入口读取细分参考 |
| 数据请求与离线演示、动态列表空态、网络图片或其他视觉素材 | [前端数据回退、空态和视觉素材](./references/frontend/fallback-and-assets.md) |
| 各端开发需要查找或补充 [**SVG**](https://www.w3.org/Graphics/SVG/) 素材（含图标和 Logo） | 默认先查 [**theSVG**](https://thesvg.org/)，按[素材来源与本地打包](./references/frontend/fallback-and-assets.md#visual-asset-sources)选用 |
| 查询设计系统，选择图标库、字体及回退字体，核对资源授权与接入 | [图标与免费字体资源指南](./references/frontend/icons-and-fonts.md) |
| 桌面、手机／平板、Web／H5、小程序的技术路线、需求与成品 | [前端产品与交付](./references/project-delivery/前端产品与交付.md) · [前端需求与评审模板](./references/project-delivery/前端需求与评审模板.md) |
| Web／H5 页面或小程序体验与交互 | [Web 模式与适配](./references/frontend/references/web-patterns.md) · [前端体验工作流](./references/frontend/experience.md) |
| Apple 原生界面、页面主题、布局、导航及控件封装 | 按语言读取 [Swift 界面实现](./references/platforms/swift.md) 或 [Objective-C 界面实现](./references/platforms/objective-c.md)。涉及 iOS 配色时同时读 [iOS 主题对比](./references/ios-theme-contrast.md) |
| Flutter 页面、组件、主题、交互状态或平台导航 | [Flutter 界面实现](./references/platforms/flutter.md) |
| Python／Qt 桌面控件与成品外观 | [Python／Qt 界面实现](./references/platforms/python-qt.md) |
| 安装／卸载面板和应用包启动 | [安装卸载管理面板](./references/shell/安装卸载管理面板基准.md) · [桌面应用安装与启动](./references/shell/桌面应用安装与启动.md) |
| Finder／Windows 资源管理器扩展的管理入口 | [桌面应用安装与启动](./references/shell/桌面应用安装与启动.md#os-extension-panels)。命中指定项目时读 [OS@Extension 入口与说明](./references/desktop/os-extension-entrypoints.md) |
| Windows 桌面应用、独立 EXE 或右键功能直接或间接依赖 Git | [Windows Git 强制体检](../jobs-git-repository/SKILL.md#windows-git-health)，分别验证经启动器和直接打开成品的路径 |
| Git 父子仓双端管理界面 | [Git 父子仓管理面板](./references/desktop/git-submodule-manager.md) |
| 登录／注册切换、侧轨变形、键盘联动 | [JobsAppDoor 切换动效](./references/auth-switch-motion/auth-switch-motion.md) |
| 中文手写与逐笔 Lottie 动画 | [汉字笔顺书写动效](./references/lottie-stroke-writing/lottie-stroke-writing.md)及其生成工具 |
| 界面测试、交付前验证、文档页面计数 | [GUI 的 CI 与实屏验收](./references/verification/gui-ci.md) · [前端页面与交互资产统计](./references/verification/frontend-inventory.md) |
| 使用、核验或恢复第三方界面和设计工具 | [外源 UI 技能与恢复](./references/project-delivery/外源UI技能与恢复.md) |

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
