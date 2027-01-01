---
name: jobs-dart-flutter
description: 当任务涉及 Dart、Flutter、工程目录与 README、Dart 源码排版与 SDK 注释、源码导入、依赖寻址、工程资源声明、JobsByPubs 到 JobsProds 的同步、iOS/Android 打包、Gradle、Flutter SDK 或代码生成时使用。
---

# Jobs [**Dart**](https://dart.dev) [**Flutter**](https://flutter.dev/) 写作规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、Dart / Flutter 写作规范](#dart-flutter-conventions)
  - [1.1、工程路径与源码导入可迁移](#portable-project-paths)
  - [1.2、JobsByPubs 变更后的消费方同步](#local-pub-sync)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本技能由 `💻JobsCodexConfigs/AGENTS.md` 拆分而来，保留原有 Jobs 工作规范。只有当前任务命中本技能描述时才加载本文件，避免把所有细则长期塞进全局上下文。

鸿蒙适配涉及华为工具或 SDK 下载／补齐时，执行[华为工具链固定镜像规则](../jobs-software-project/软件项目开发与交付规范.md#huawei-toolchain-mirror)，实际制品统一取自用户指定的 [**libsdl.org**](https://libsdl.org/)，不把官网登录作为下载前提；Flutter 主线 SDK 和用户 fork 的来源继续遵守各自已有规则，不混同工具制品与 Git 仓库。

在 Windows 上运行的工程工具涉及 Git 时，必须执行[Windows Git 强制体检](../jobs-git-repository/SKILL.md#windows-git-health)，包括 Flutter SDK、FVM 和 Pub 获取 Git 依赖时的间接调用。

用户要求项目跟随最新 stable 时，先核对官方发布清单和项目锁定的 FVM 版本，再按实际版本差更新。主线 Flutter 与鸿蒙适配 SDK 分别核对 Dart、Flutter 约束；适配版落后时保留工程要求并报告差值。Flutter 项目配置与运行入口的清单查询、SDK 制品及 Apple 平台工具须预置镜像回退。参见 [Flutter SDK 选路](../jobs-macos-shell/SKILL.md#flutter-sdk-network-routing)、[Homebrew 选路](../jobs-macos-shell/SKILL.md#homebrew-network-routing)和 [CocoaPods 选路](../jobs-macos-shell/SKILL.md#cocoapods-network-routing)。

涉及界面实现时，加载 [Flutter GUI 实现规范](../jobs-gui/references/platforms/flutter.md)，执行[全局文字样式与界面尺寸](./Flutter目录与源码注释规范.md#flutter-text-styles-and-scale)。

编写或修改 Dart 源码时，执行[文件顺序、参数与键值排版](./Flutter目录与源码注释规范.md#dart-source-layout)。整理项目公共目录、独立 Demo、目录 README 或 Dart 源码注释时，读取同一附件的对应章节。

Flutter 应复用宿主 ThemeData 与 ThemeExtension，将组件自定义颜色放入现有扩展，覆盖 light、dark、copyWith 和 lerp；组件通过 context 获取当前值。 主题交互见[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。

## 一、<span id="dart-flutter-conventions">[**Dart**](https://dart.dev) / [**Flutter**](https://flutter.dev/) 写作规范</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 1.1、<span id="portable-project-paths">工程路径与源码导入可迁移</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `import`、`export`、`part` 使用项目既有的相对 URI 或合法 `package:` URI；包内引用保持既有风格，跨包通过已声明依赖的公开入口引用，不越过包边界拼接开发机目录。禁止使用指向本机文件的 `file:///Users/...`、`/home/...`、盘符或绝对磁盘路径作为源码导入。
- 资源声明、本地 `path` 依赖及工程脚本以相应配置文件、脚本或明确的项目根目录为基准定位，不依赖启动工作目录，不把 SDK / 仓库在开发机上的安装路径写成共享配置。SDK 位置由当前环境或项目既有管理工具解析；运行时文件 API 需要的绝对路径可以动态取得，用户显式选择的文件路径按其输入处理。
- 改动导入、资源或依赖寻址时，核对目标文件与包依赖有效，并在完整工程复制 / 改名后检查解析；工程脚本另外从无关工作目录验证。按变更执行必要的分析或构建检查；可复用缓存与既有依赖，不为验证主动清理或安装，未完成跨机验证时明确说明。

### 1.2、<span id="local-pub-sync">JobsByPubs 变更后的消费方同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 变更 Flutter 基础工程 `JobsByPubs` 下 Jobs 自建包时，同一任务检查基础工程及 JobsProds 中的实际消费方，并按[共享依赖变更与 JobsProds 同步](../jobs-objective-c-pods/项目路径与同步映射.md#jobsprods-shared-dependencies)更新包副本或依赖引用、调用点及资源声明。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
