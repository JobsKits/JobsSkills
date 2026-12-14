# Jobs [**Flutter**](https://flutter.dev/) 目录与 [**Dart**](https://dart.dev/) 源码注释规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

[toc]

---

## 🔥 <span id="前言">前言</span>

> 本附件由 [jobs-dart-flutter](./SKILL.md) 加载，适用于 Jobs 自维护的 Flutter 工程。以下目录边界由 Flutter 强 Demo 工程确认。迁移其他既有工程目录按其任务授权执行。

## 一、<span id="flutter-common-directory">公共目录与业务目录</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `lib/pages/` 收业务页面和可独立运行的教学 Demo。`lib/commons/` 收跨页面使用的基础能力、服务、国际化、样式、配置及资源对象。
- `lib/commons/core/index.dart` 导出 Core 的公开入口，再由 `lib/commons/index.dart` 汇总各公共分组的 `index.dart`。内部实现按实际依赖导入，避免公共导出绕回自身。
- 主题、颜色、字体、圆角、尺寸和可复用视觉装饰归 `commons/style/`。配置和资源索引按实际职责归入公共分组。业务代码以具名对象引用图片、视频、字体或 JSON，实际资源文件的存放与打包由 `pubspec.yaml` 管理。

## 二、<span id="flutter-demo-directory">Demo 目录与目录记录</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 工程内的 Demo 根目录为 `lib/pages/demos/`。首页每个 Section 对应一个 `Section@分组名` 文件夹并附 `README.md`。已有下级分组用嵌套 Section 表示。每项演示放在所属 Section 的 `Demo@名字/`，可放独立 `main()`、专用组件、模型、生成配套文件、资源和使用说明。多组复用同一实现时保留一个源码位置，各组说明指向真实入口。
- 同一框架或主题的多项演示收进 `Demo@专题名`。首页打开专题编号列表，列表按教学顺序打开具体页面。子项保留稳定 ID 和独立调试入口，跨专题示例共享同一实现。
- `lib/pages/demo_hub/` 放目录展示、分组、登记和连接演示的代码。此目录的 `README.md` 写清什么文件可以归入，具体演示实现归各 Demo 目录。
- 合并旧 Demo 目录时，核对真实入口与独有文件，再同步源码引用、目录登记、资源声明、测试和运行入口。确认实现和资料已有去向后移除旧目录。跨功能共享的能力按职责维护。
- 每个项目自维护目录都要有 `README.md`，简要说明目录用途、适合纳入的文件、现有主要文件和子目录，有独立入口时明确位置。工具生成目录、缓存、构建产物和第三方目录排除。 Android 的 `res/` 子目录若会把 Markdown 当成原生资源并导致编译失败，由上级 `res/README.md` 逐项说明。
- 新增、移动、改名、删除文件或目录，以及更改目录职责或入口时，在同一变更中更新受影响的目录和上级目录 README。提交交付前核对文档里的路径、入口和内容是否对应实际文件。

## 三、<span id="flutter-beginner-comments">给初学者读的源码注释</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 每个 Jobs 自维护的 `*.dart` 文件在指令区下方写简短自述，例如 `// 作用：注册演示入口，供首页列表和搜索打开页面。` 入口、导出文件、模型和测试都适用。可独立运行的文件在自述中写对应的实际运行命令，例如 `flutter run -t 'lib/pages/demos/Section@分组/Demo@功能/功能.dart'`。
- 在关键的 Flutter／Dart SDK API 附近用通俗中文说明它做什么、何时执行，以及代码为何要在此调用。参数、返回值或生命周期容易让初学者误解时，补充本例实际依赖的行为。
- Builder 教学每页聚焦一种构建 API。重点用简短、通俗的中文注释交代回调何时执行、参数从哪来、通知源和资源释放时机。页面只摆放观察区别所需的内容，保留独立 `main()` 和可验证的最小操作。
- 优先解释启动顺序、Widget 生命周期、`BuildContext` 查找范围、布局约束、路由跳转和返回值、异步结束后的 `mounted` 检查、Controller 和 Stream 的释放、平台通道的请求响应，以及 Widget 测试如何模拟点击和推进帧。按本文件实际调用选择要讲的内容。
- 例如在异步请求后读取页面状态前，可写 `// 等待期间页面可能已被关闭，先确认它还在组件树中，再更新界面。` 简单赋值、显而易见的 Widget 属性和重复调用保持好读。同一机制在相关代码的首次使用处或统一封装处讲明。

## 四、<span id="dart-source-layout">文件顺序、参数与键值排版</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 文件依次放 `import`、`export`、`part` 等指令、文件自述、实际存在的顶层 `main()`、其他声明。现有 `main()` 紧跟自述并保留签名及注解。没有入口的文件在自述后接其他声明。`library` 或 `part of` 仍放在语法要求的位置。版权、语言版本及分析器指令和附属于声明的注解保留在各自要求的位置。
- `dart:`、`package:` 和相对路径的 `import` 连续排列，导入区内部不插空行，保留相关注释及其归属。导入区与前后其他区块各隔一个空行。带 `show`、`hide`、`as` 或条件分支的导入可按需换行，仍与相邻导入紧接。
- 多参数构造器、复杂调用、嵌套 Widget 和非简单的参数声明按层次缩进。同一层的参数或实参各占一行，闭合符号与该层起始位置对齐。短小且能一眼读完的值表达式、纯位置标量列表和简单辅助函数可以保留紧凑形式。
- 键值形式逐项提行。Dart 的 `Map` 字面量、命名实参和命名 Record 字段，以及源码内嵌的 JSON 对象，都按各自层级缩进，每组键值从独立一行开始。嵌套对象逐层展开，空 `Map` 可写成 `{}`。嵌入的静态 JSON 需要保留原字符串字节时，用相邻字符串字面量分行，原有空白、转义和键序原样保留。
- 在支持此选项的项目中，`analysis_options.yaml` 配置顶层 `formatter`，使用 `trailing_commas: preserve`，并在纵向展开的参数、`Map` 条目或 Record 字段末尾写尾逗号。此选项要求 Dart 语言版本至少为 3.8。 [Dart 格式化配置](https://dart.dev/tools/dart-format#preserve-trailing-commas)
- 较新的 `dart format` 会在不同类别的导入之间加空行。若项目没有统一的导入收紧步骤，可用 `// dart format off` 和 `// dart format on` 仅包住需要保护的导入区，正文继续自动格式化。用工程实际 SDK 核对导入区和参数排布。纯排版修改保留参数顺序、语义和原有注释，第三方、生成及所有权不明源码排除。 [Dart 格式化范围](https://dart.dev/tools/dart-format#disable-formatting)

```yaml
formatter:
  trailing_commas: preserve
```

```dart
// dart format off
import 'package:flutter/widgets.dart';
import 'package:jobs_demo_foundation/jobs_demo_foundation.dart' show JobsDemoScale;
import 'review_body.dart';
// dart format on

// 作用：把示例正文嵌入统一的页面边距。

class ReviewPanel extends StatelessWidget {
  const ReviewPanel({
    super.key,
    required this.title,
    required this.onChanged,
  });

  final String title;
  final ValueChanged<String> onChanged;

  @override
  Widget build(BuildContext context) {
    final scale = JobsDemoScale.of(context);
    return Padding(
      padding: EdgeInsets.symmetric(
        horizontal: scale.width(12),
        vertical: scale.height(8),
      ),
      child: ReviewBody(
        title: title,
        onChanged: onChanged,
      ),
    );
  }
}
```

```dart
import 'package:flutter/widgets.dart';

// 作用：显示包含不同值类型的 JSON 示例。
// 独立运行：flutter run -t 'lib/pages/demos/Demo@键值排版/键值排版.dart'

void main() {
  runApp(
    const Directionality(
      textDirection: TextDirection.ltr,
      child: Text(_json),
    ),
  );
}

const _json =
    '{'
    '"name":"Jobs",'
    '"age":"18",'
    '"enabled":null,'
    '"items":[1,"2",null]'
    '}';
```

## 五、<span id="flutter-text-styles-and-scale">全局文字样式与界面尺寸</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 将项目自定义的 `TextStyle` 统一收在可公开引用的样式层，以具名样式供 Theme、公共组件、页面和 Demo 使用。主题颜色由当前上下文提供，页面用集中样式表达自身语义。强 Demo 工程的应用级入口为 `lib/commons/style/app_text_styles.dart` 的 `AppTextStyles`。可独立复用的包从自身主题和比例尺提供文字样式，保持可独立消费。
- Jobs 自维护 Flutter 工程内，项目自行设置的界面宽高、边距、间距、圆角、边线、图标、绘制尺寸和 `fontSize` 统一走现有比例尺。强 Demo 工程优先用 `JobsDemoScale.of(context)` 读取当前视图，再按用途调用 `width()`、`height()`、`radius()` 或 `font()`。脱离 `BuildContext` 的绘制器、组件助手优先从调用者接收已解析的比例尺。已有的 `.dw`、`.dh`、`.dr`、`.dsp` 数字扩展沿用 `JobsDemoScale.current` 的取值规则。
- 同一界面尺寸只换算一次，由 `font()` 处理工程的设计字号，Flutter 按系统无障碍文字缩放渲染。按当前约束计算所得的尺寸、比例与透明度、行高倍率、时间、索引、业务数据、原生协议或固定参考坐标按原单位处理。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
