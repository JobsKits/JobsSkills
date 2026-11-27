# Jobs [**Flutter**](https://flutter.dev/) GUI 实现规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、图标、资源声明与测试字体](#icon-assets)
- [二、iOS 页面主题对比](#ios-theme-contrast)
- [三、唯一 Demo 目录](#single-demo-directory)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 修改 Flutter 界面、主题、图标资源或界面 Demo 时读取本附件。多端交互执行 [GUI 主规范](../../SKILL.md)，源码导入与 SDK 工具链执行 [Dart / Flutter 语言规范](../../../jobs-dart-flutter/SKILL.md)。

涉及 Flutter 完整项目规划、跨端选型或产品交付方案时，必须按任务读取共用[《软件项目开发与交付规范》的前端技术栈](../project-delivery/前端产品与交付.md#frontend-stack)、[分级验收](../../../jobs-software-project/软件项目开发与交付规范.md#acceptance)与[发布交接](../../../jobs-software-project/软件项目开发与交付规范.md#release-delivery)中的命中章节，不无条件加载全文。普通页面或局部修复不因此扩大为全量交付任务；保留既有项目确认的方案，框架、插件及平台版本按实际目标重新核验。

完整 0 到 1 项目先按[主 Skill](../../../jobs-software-project/SKILL.md)生成需求与评审文档；前端路线未明确时询问“标准型／通用型／混合型”。缺失项留白、不确定项用红字标记，不把规范默认路线视为已确认方案。

界面 Widget 按显示与交互职责拆分，复用当前工程的状态管理和路由入口。

## 一、<span id="icon-assets">图标、资源声明与测试字体</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Flutter 项目中需要用到 UI 图标时，先去 [**iconfont**](https://www.iconfont.cn/) 找合适图标；优先复用项目已有图标库、命名和视觉风格。iconfont 无合适素材时，按全局公约主动搜索官方站点、[**Wikipedia**](https://www.wikipedia.org/) / [**Wikimedia**](https://www.wikimedia.org/) 等可追溯来源，无须再次确认；用户指定素材优先。下载到本地并保留来源与许可，默认通过打包资源加载，不使用运行时外链。
- 新图标落地时，按当前项目资源体系放入 `assets/`、字体图标目录或既有资源目录，并同步 `pubspec.yaml`、资源常量、README 资源说明和必要的平台端配置。
- 如果采用字体图标方式集成，要记录并统一维护图标名称、unicode / class 信息；业务代码里不要散落硬编码 codepoint，优先通过统一常量、枚举、模型或封装入口引用。
- 测试所用 SDK 字体等资源同样不得硬依赖 `.fvm/flutter_sdk`。通过官方 Flutter 入口运行时可从其导出的 `FLUTTER_ROOT` 动态定位，并明确检查环境值与文件存在；不能假定 `Isolate.resolvePackageUri` 在 `flutter_tester` 中可用，须以实际宿主运行验证。

## 二、<span id="ios-theme-contrast">iOS 页面主题对比</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 制作或修改运行于 iOS 的 Flutter 页面、主题色及文字样式时，必须读取并执行 [iOS 主题对比共同规范](../ios-theme-contrast.md)。
- 独立设置页各宿主的 AppBar 右侧入口与主题行遵循[设置页交互](../../SKILL.md#settings-page-controls)，直接更新应用主题状态。
- 使用项目既有主题的主文字、次文字、页面 / 卡片背景角色成对配置并随有效主题更新；按真实局部背景验收白天、黑夜和跟随系统，不把固定浅灰或低透明度当作通用副标题颜色。

## 三、<span id="single-demo-directory">唯一 Demo 目录</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每个 Jobs 自维护的 Flutter App 工程统一用 `lib/demos/` 收纳工程内的演示。沿用 Swift 工程的 `Demo@名字` 命名。名字用中文功能名或框架正式名称，目录内放实际入口、专属组件、模型、生成配套文件、资源和说明。
- 同一框架或主题有多项演示时，将子目录收进一个 `Demo@专题名`，首页从专题进入编号列表，再由子项打开具体页面。组内序号按教学顺序维护。子项保留稳定 ID 和独立调试入口。跨专题共享的示例复用同一实现。
- 合并旧 Demo 目录时，先核对转发目标和独有文件，再更新源码引用、目录登记、资源声明、测试和运行入口。确认功能和资料已有去向后移除旧目录。多功能共用的组件、资源和独立包按各自职责维护。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
