# 前端页面与交互资产统计

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、前端页面数](#frontend-page-count)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 软件工程 README 的界面统计口径。格式、后端接口和第三方依赖统计见 [项目统计通则](../../../jobs-markdown-docs/README规范-项目统计条款.md)。

## 一、<span id="frontend-page-count">前端页面数</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

对于前端项目（[**iOS**](https://developer.apple.com/ios/)、[**Android**](https://developer.android.com)（含 [**HarmonyOS**](https://developer.huawei.com/consumer/cn/harmonyos/)）、Web），要写清楚具体有多少个页面（含子页面）。

  计数口径必须写明，否则数字不可比：

  - 计数单位：路由条目 / `ViewController` / `Activity` / 页面组件，四选一并注明
  - 弹层、半屏、浮层是否计入，需明确
  - H5 容器、跨端容器是否单独计数，需明确
  - 建议同时给出路由数，便于与页面数交叉核对

  填写表格：

  | 端 | 页面数 | 子页面数 | 路由数 | 计数口径 |
  | --- | --- | --- | --- | --- |
  | iOS | | | | |
  | Android（含鸿蒙） | | | | |
  | Web | | | | |

- 前端交付以页面为最小单元，后端接口数用于对应业务范围的核对。
- 交叉校验：正常情况下页面数与接口数比例在 1:2 ~ 1:5 之间，偏离过大需在备注中说明原因，如中台型、平台型后端。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
