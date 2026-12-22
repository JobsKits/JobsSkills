# 图标与免费字体资源指南

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、快速选择](#quick-selection)
- [二、设计系统与规范](#design-systems)
  - [2.1、官方说明](#design-system-references)
- [三、图标库与图标平台](#icon-libraries)
  - [3.1、资源清单](#icon-sources)
  - [3.2、需要保留的差异](#icon-license-differences)
  - [3.3、官方说明与许可来源](#icon-official-references)
- [四、免费字体网站](#font-directories)
  - [4.1、官方说明](#font-directory-references)
- [五、可直接考虑的免费字体](#font-candidates)
  - [5.1、OFL 字体的项目使用](#ofl-font-use)
  - [5.2、官方许可来源](#font-license-references)
- [六、项目选型规则](#selection-rules)
  - [6.1、图标](#selecting-icons)
  - [6.2、字体](#selecting-fonts)
  - [6.3、无既有规范时的默认候选](#default-candidates)
- [七、接入记录模板](#adoption-record)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 用于 App、网站、管理后台和设计稿中的图标与字体检索、比较及选型。优先考虑用户指定资源、项目已有设计系统、目标平台、界面风格和实际用途。查找或补充具体视觉素材时，按[前端视觉素材规范](./fallback-and-assets.md#frontend-fallback-and-assets)执行。

## 一、<span id="quick-selection">快速选择</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

| 需求 | 优先参考 | 选择理由 |
| --- | --- | --- |
| 查询 Material Design 3 设计规范 | [**Material Design 3**](https://m3.material.io/) | 查询组件、颜色、排版、形状和动效等设计指导 |
| 维护采用 Material Design 2 的项目 | [**Material Design 2**](https://m2.material.io/) | 对照项目原有设计规范，保持界面一致 |
| 查找或补充 [**SVG**](https://www.w3.org/Graphics/SVG/) 素材 | [**theSVG**](https://thesvg.org/) | 各端开发都先查这里，尤其适合品牌图标和 Logo。找不到时按[素材来源顺序](./fallback-and-assets.md#visual-asset-sources)继续查找 |
| 搜索不同风格的图标并进行比较 | [**Iconify**](https://icon-sets.iconify.design/) | 聚合多个图标集，适合作为搜索入口 |
| 查找中文社区图标素材 | [**iconfont**](https://www.iconfont.cn/) | 查找作者发布的图标、图标集和相关矢量素材 |
| 为通用 App 或网站选一套简洁线性图标 | [**Lucide**](https://lucide.dev/icons/) | 统一的设计规则，支持调整颜色、尺寸和线宽 |
| 同一图标需要线框与填充状态 | [**Remix Icon**](https://remixicon.com/) | 提供线框和填充风格，便于表达选中状态 |
| 需要多种粗细、填充或双色样式 | [**Phosphor Icons**](https://phosphoricons.com/) | 同一家族提供六种样式 |
| Apple 平台原生应用的界面图标 | [**SF Symbols**](https://developer.apple.com/sf-symbols/) | 与 Apple 系统字体及原生界面配合 |
| 挑选中文免费字体 | [**100font**](https://www.100font.com/)、[**猫啃网**](https://www.maoken.com/) | 按字体风格、语言和授权说明筛选 |
| 挑选通用开源字体 | [**Google Fonts**](https://fonts.google.com/) | 查询英文、中文和其他语言的字体 |
| 在网页工程中安装与管理字体 | [**Fontsource**](https://fontsource.org/) | npm 包、自托管和版本管理 |
| 选择代码、终端和日志字体 | [**JetBrains Mono**](https://www.jetbrains.com/lp/mono/) | 面向开发者的等宽字体 |

## 二、<span id="design-systems">设计系统与规范</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

Material Design 3 与 Material Design 2 提供整套 UI 设计规范。具体图标素材可从 [**Material Symbols**](https://fonts.google.com/icons) 等图标库获取。

| 资源 | 主要用途 | 选用建议 |
| --- | --- | --- |
| [Material Design 3](https://m3.material.io/) | 查询设计基础、颜色、排版、图标、形状、动效和组件规范 | 项目采用 M3 时，以其规范组织界面，并结合目标平台的组件实现文档 |
| [Material Design 2](https://m2.material.io/) | 查询 M2 的设计规范、组件和交互指导 | 维护 M2 项目时用于保持一致，按项目需求决定是否迁移到 M3 |

### 2.1、<span id="design-system-references">官方说明</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [Material Design 3 入门与结构](https://m3.material.io/get-started)
- [Material Design 2 介绍](https://m2.material.io/guidelines/material-design/introduction.html)

## 三、<span id="icon-libraries">图标库与图标平台</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 3.1、<span id="icon-sources">资源清单</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

| 资源 | 特点与适用场景 | 免费范围与授权要点 |
| --- | --- | --- |
| [theSVG](https://thesvg.org/) | 按品牌名、产品名搜索 SVG 图标和 Logo | 核对具体素材的许可及品牌方的标识使用规范 |
| [iconfont](https://www.iconfont.cn/) | 搜索作者发布的图标集、挑选业务图标和管理矢量素材 | 逐项核对素材能否商用及平台规则 |
| [Iconify](https://icon-sets.iconify.design/) | 聚合多个图标库，可搜索同一含义的图标并比较风格 | 核对所选图标集的许可证 |
| [Lucide](https://lucide.dev/icons/) | 统一的线性图标，支持调整颜色、尺寸和线宽，适合工具类 App、网站和管理后台 | 主要采用 ISC。官方许可列出的 [**Feather**](https://feathericons.com/) 衍生图标适用 MIT 条款 |
| [Remix Icon](https://remixicon.com/) | 提供线框和填充版，可取 SVG 或 PNG，适合导航、功能入口和选中状态 | 按 Remix Icon License v1.0 用于普通个人或商业项目 |
| [**Tabler Icons**](https://tabler.io/icons) | 覆盖范围广，支持线框和填充风格，可调整尺寸、颜色和线宽 | 图标源码采用 MIT。官网另有付费打包下载 |
| [Phosphor Icons](https://phosphoricons.com/) | 提供 Thin、Light、Regular、Bold、Fill、Duotone 六种样式，适合统一产品图标风格 | 免费开源，MIT 许可 |
| [**IconPark**](https://iconpark.oceanengine.com/home) | 提供线性、填充、双色、多色主题，可补充彩色功能图标 | Apache-2.0。官方仓库已于 2025-12-08 归档 |
| [SF Symbols](https://developer.apple.com/sf-symbols/) | Apple 官方符号库，与系统字体配合，支持多种字重、尺寸和渲染模式 | 按 Apple 专门条款使用。App 图标、Logo 和其他商标用途禁用该符号及易混淆的相似图像 |
| [**Font Awesome**](https://fontawesome.com/) | 提供 SVG、图标字体及 CSS 工具，适合网页项目 | Free 版可以商用，保留相应版权和署名。Pro 版按其专门许可核对 |
| [Google Material Symbols](https://fonts.google.com/icons) | 支持样式与字重等变体，可下载 SVG 和 PNG | Apache-2.0。接入方式见官方指南 |

### 3.2、<span id="icon-license-differences">需要保留的差异</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- **分别核对聚合平台与素材的授权。** 从 Iconify 或 iconfont 找到素材后，通过对应图标集、作者声明或素材页面确认具体使用条件。
- **Remix Icon 按实际版本核对许可。** 当前版本采用 Remix Icon License v1.0，允许图标作为普通产品中的界面元素。该许可禁止将图标作为独立产品分发或销售、用于竞争性图标库，或用作自身 Logo、商标或品牌标识。第三方品牌图标还受对应商标权约束。
- **IconPark 已归档。** 可按许可复用现有 SVG。引入框架依赖前，另行核对兼容性与维护状态。
- **SF Symbols 优先用于 Apple 平台的界面。** 跨平台分发及修改特定符号前核对 Apple 条款。用目标系统版本检查所需符号和渲染功能。
- **Font Awesome Free 的许可按文件类型区分。** SVG／JS 图标采用 CC BY 4.0，字体采用 SIL OFL 1.1，其他代码采用 MIT。保留原始署名与版权注释。

### 3.3、<span id="icon-official-references">官方说明与许可来源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [iconfont 用户服务协议](https://terms.alicdn.com/legal-agreement/terms/platform_service/20220704165734807/20220704165734807.html)
- [Iconify 图标集与各集许可证](https://github.com/iconify/icon-sets/blob/master/collections.md)
- [Lucide 官方许可](https://lucide.dev/license)
- [Remix Icon 官方仓库](https://github.com/Remix-Design/RemixIcon)
- [Remix Icon License](https://github.com/Remix-Design/RemixIcon/blob/master/License)
- [Tabler Icons 官方资源与免费范围](https://tabler.io/icons)
- [Phosphor 官方 SVG 资源与许可](https://github.com/phosphor-icons/core)
- [Phosphor 样式与网页接入](https://github.com/phosphor-icons/web)
- [IconPark 官方仓库与归档状态](https://github.com/bytedance/IconPark)
- [Apple SF Symbols 使用指南](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
- [Font Awesome Free 许可说明](https://github.com/FortAwesome/Font-Awesome#license)
- [Google Material Symbols 指南](https://developers.google.com/fonts/docs/material_symbols)

## 四、<span id="font-directories">免费字体网站</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

> 这些网站用于查找与比较字体。字体文件的商用、嵌入、修改和再分发范围，以对应字体的许可为准。

| 资源 | 适用场景 | 免费范围与使用说明 |
| --- | --- | --- |
| [100font](https://www.100font.com/) | 查找中文字体，按黑体、宋体、楷体、手写、标题、像素等类别及许可类型筛选 | 以免费商用字体整理为主。逐款查看作者声明或许可证，核对 App 与网页嵌入范围 |
| [猫啃网](https://www.maoken.com/) | 查找中文创意字体、手写字体和标题字体，可查看预览、授权说明及原始来源 | 同时收录免费与付费资源。按用途筛选并查作者授权 |
| [Google Fonts](https://fonts.google.com/) | 查找英文、中文及其他语言的开源字体，适合设计选型和网页项目 | 可用于商业和非商业项目，按所选字体的开源许可证使用 |
| [Fontsource](https://fontsource.org/) | 在网页工程中通过 npm 安装字体，自行托管并固定版本 | 收录 Google Fonts 和其他来源的开源字体，逐款查阅许可 |

### 4.1、<span id="font-directory-references">官方说明</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [Google Fonts 开源及商用说明](https://developers.google.com/fonts/)
- [Fontsource 项目介绍与接入方式](https://fontsource.org/docs/getting-started/introduction)
- [猫啃网字体下载与授权常见问题](https://www.maoken.com/maoken-faq.html)

## 五、<span id="font-candidates">可直接考虑的免费字体</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

> 以下用途为选型建议。这些字体的官方原始版本采用 [**SIL Open Font License 1.1（OFL 1.1）**](https://openfontlicense.org/)。

| 字体 | 建议用途 | 使用要点 |
| --- | --- | --- |
| [**思源黑体 Source Han Sans**](https://github.com/adobe-fonts/source-han-sans) | 中文 App、网站、管理后台、文档正文 | 通用中文无衬线字体候选，按项目所需语言和字重选用 |
| [**思源宋体 Source Han Serif**](https://github.com/adobe-fonts/source-han-serif) | 文章阅读、正式材料、书籍排版 | 需要宋体风格和书面感的内容候选 |
| [**霞鹜文楷 LXGW WenKai**](https://github.com/lxgw/LxgwWenKai) | 阅读页面、笔记、文化类内容 | 具有手写感的中文字体。作者明确允许商用、嵌入软件与 App |
| [**Inter**](https://rsms.me/inter/) | 英文界面、按钮、表格和数据展示 | 英文及其他受支持语言的界面字体候选，可搭配中文字体 |
| [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | 代码编辑、终端、日志和代码片段展示 | 面向开发者的等宽字体，中文内容另配合适的回退字体 |

### 5.1、<span id="ofl-font-use">OFL 字体的项目使用</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 可以用于普通商业项目，也可以将字体嵌入软件。
- 将字体文件随项目分发时，保留版权声明和对应的 `LICENSE` 或 `OFL.txt`。
- 字体可与软件一同分发，包括付费软件。字体文件本身禁止单独销售。
- 修改并发布字体时，继续遵守 OFL，以及原字体声明的保留名称等要求。
- 使用字体制作的文档或其他作品，不会仅因使用该字体而被要求采用 OFL 发布。

### 5.2、<span id="font-license-references">官方许可来源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- [SIL OFL 官方常见问题](https://openfontlicense.org/ofl-faq/)
- [思源黑体 LICENSE](https://github.com/adobe-fonts/source-han-sans/blob/master/LICENSE.txt)
- [思源宋体 LICENSE](https://github.com/adobe-fonts/source-han-serif/blob/master/LICENSE.txt)
- [霞鹜文楷 OFL.txt](https://github.com/lxgw/LxgwWenKai/blob/main/OFL.txt)
- [霞鹜文楷授权信息](https://github.com/lxgw/LxgwWenKai#授权信息)
- [Inter LICENSE](https://github.com/rsms/inter/blob/master/LICENSE.txt)
- [JetBrains Mono OFL.txt](https://github.com/JetBrains/JetBrainsMono/blob/master/OFL.txt)

## 六、<span id="selection-rules">项目选型规则</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 6.1、<span id="selecting-icons">图标</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 优先延续项目已有的图标库与设计语言。用户明确指定资源时，按用户要求选择并核对适用条件。
- 一个界面的常规功能图标以一套图标库为主，保持线宽、圆角、视觉尺寸和填充方式一致。
- 已选图标库缺少业务图标时，按[素材来源顺序](./fallback-and-assets.md#visual-asset-sources)补充，保持视觉风格一致。
- 记录图标名称、所属图标集、来源链接及许可。从聚合平台获取时保留原始作者或项目来源。
- 根据目标平台支持的资源格式和既有接入方式选择文件。有多尺寸需求时优先考虑可缩放的矢量资源。
- 按对应许可分别核对普通功能图标、品牌图标和 App 图标的使用条件。

### 6.2、<span id="selecting-fonts">字体</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 优先延续项目已有字体体系。新选字体时明确用于正文、标题、数字还是代码。
- 先确认目标语言和字符覆盖范围，再决定字体与回退字体的组合。用真实多语言文案检查缺字、回退、字重与布局。
- 需要打包到 App 或作为 Web Font 使用时，确认许可覆盖字体嵌入与相应分发方式。
- “可以免费用于商业设计”与“可以嵌入、修改、再分发字体文件”分别核对。
- 按需要选择字重与字体文件，避免引入项目没有使用的整套变体。
- 如需子集化、修改字体或转换格式，结合具体字体许可中的修改与命名条件处理。

### 6.3、<span id="default-candidates">无既有规范时的默认候选</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

| 项目部分 | 默认候选 |
| --- | --- |
| 通用界面图标 | Lucide |
| 中文界面文字 | 思源黑体 |
| 英文界面文字 | Inter |
| 代码与日志展示 | JetBrains Mono |
| Apple 原生界面图标 | SF Symbols，结合目标系统版本和 Apple 使用条款 |

这些组合用于缩小初始选择范围，最终应以项目整体风格、实际显示效果和资源许可为准。

## 七、<span id="adoption-record">接入记录模板</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

选用资源后，可在项目文档中保留以下记录，便于后续维护与替换。

```markdown
### 图标与字体资源

- 设计系统：
- 图标库及版本：
- 图标名称、图标集及来源链接：
- 图标样式约定：
- 中文字体及字重：
- 英文字体及字重：
- 代码字体：
- 回退字体：
- 字体来源链接：
- 图标与字体各自的许可、署名及许可文件位置：
- 接入方式：
```

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
