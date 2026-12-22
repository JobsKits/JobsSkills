# 前端数据回退、空态和视觉素材

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、数据、空态与本地资源](#frontend-fallback-and-assets)
  - [1.1、素材来源与本地打包](#visual-asset-sources)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 适用于界面涉及动态数据、图片与图标的任务。具体平台的代码封装、界面状态和验收见 [Jobs GUI](../../SKILL.md) 的相应入口。

## 一、<span id="frontend-fallback-and-assets">数据、空态与本地资源</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 所有前端统一执行“服务端优先、本地演示回退”：页面进入 / 刷新和用户写操作都正常请求 API；首屏可先绘制本地假数据让 UI 立即出现，请求成功后用服务端响应替换，失败、超时或响应无法解析时继续用本地假数据并在本地处理可演示操作。接口恢复后，后续成功响应自动覆盖为真数据，不需要手动切换模式。用短且可配置的超时保证未部署服务器时仍能快速看到页面。
- 前端每个动态数据列表都必须提供无数据占位和重新加载入口。iOS 优先复用 Jobs `JobsEmptyAuto` 的 UIButton 空态模块；其它端使用项目既有等价控件，不用单行错误文字替代完整空态。

### 1.1、<span id="visual-asset-sources">素材来源与本地打包</span>

- 用户指定素材或来源时优先按指定内容执行。各端软件开发需要查找或补充 [**SVG**](https://www.w3.org/Graphics/SVG/) 素材时，先在 [**theSVG**](https://thesvg.org/) 搜索。品牌图标和 Logo 按品牌名或产品名查找。
- theSVG 没有合适的 SVG 时，再查 [**阿里巴巴矢量图标库 iconfont**](https://www.iconfont.cn/)。其他格式的图片、图标、占位图、圆形图标等仍先查 iconfont。
- iconfont 也没有合适素材时，主动通过 [**Google**](https://www.google.com/) 搜索官方站点、[**Wikipedia**](https://www.wikipedia.org/) 或 [**Wikimedia Commons**](https://commons.wikimedia.org/) 等可追溯来源，尤其是国旗、组织标识等专有实体。切换来源无须再次确认。
- 核对素材主体、来源与许可，下载到项目本地资源目录并记录出处。除非用户明确要求网络图片，运行时使用打包资源，不引用外链。不得使用来源不明图片、临时纯色块或无意义占位替代。
- 用户明确要求网络图片时，按上述素材来源顺序选取；界面先显示已随应用打包的本地 Logo，再异步加载选定来源的图片，失败后保留本地 Logo。部署说明要写明 API 回退、占位、图片兜底和离线预览方式。
- 为项目选择整套功能图标、字体或回退字体时，按[图标与免费字体资源指南](./icons-and-fonts.md)核对设计一致性、字符覆盖和具体版本的许可证。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
