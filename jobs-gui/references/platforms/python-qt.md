# Jobs [**Python**](https://www.python.org/) 桌面 GUI 实现规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、跨端图形软件主题](#cross-platform-themes)
- [二、Qt 桌面控件与验收](#qt-desktop-controls)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 修改 Python 桌面应用时读取本附件。跨端行为执行 [GUI 主规范](../../SKILL.md)，[**Qt**](https://doc.qt.io/) 的实现参考按项目实际框架选用，Python 环境与构建执行 [Python 语言规范](../../../jobs-python/SKILL.md)。

涉及 Python 桌面产品规划、跨端打包交付或验收方案时，必须按任务读取共用[《软件项目开发与交付规范》的桌面产品要求](../project-delivery/前端产品与交付.md#desktop)、[分级验收](../../../jobs-software-project/软件项目开发与交付规范.md#acceptance)与[发布交接](../../../jobs-software-project/软件项目开发与交付规范.md#release-delivery)中的命中章节，不无条件加载全文。普通脚本或局部修复不因此扩大交付范围；保留既有项目确认方案，Python、打包器、运行依赖及目标系统版本重新核验。

完整 0 到 1 项目先按[主 Skill](../../../jobs-software-project/SKILL.md)生成需求与评审文档；前端路线未明确时询问“标准型／通用型／混合型”。缺失项留白、不确定项用红字标记，不把规范默认路线视为已确认方案。

## 一、<span id="cross-platform-themes">跨端图形软件主题</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- Python 桌面 GUI 按[平台主题规则](../../SKILL.md#theme-by-platform)提供四项主题。初始默认跟随系统，保存明确选择并重启恢复。系统外观变化即时刷新跟随系统和液态玻璃的窗口，白天和黑夜保持固定。
- Qt 项目复用应用现有主题管理器。全局调色板和控件样式用同一组语义颜色，自绘窗口内容、画布、图标、列表弹层、日志高亮订阅同一变化。横纵表头、交叉角按钮、滚动条、禁用态与颜色图例一并检查。
- 通过可运行窗口检查[桌面主题与材质回退](../../SKILL.md#desktop)、重启恢复、系统外观变化和特殊控件。核对目标平台的实际颜色和交互，记录未实测平台。

## 二、<span id="qt-desktop-controls">Qt 桌面控件与验收</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 主窗口使用 Qt 窗口标题属性设置原生标题。在原生成品窗口检查标题，Qt 内容区截图用于检查应用内布局。
- Qt 原生下拉若把活动项盖在触发控件上，按 [下拉通用规则](../../SKILL.md#dropdown-control-layout)复用可操控的一层弹出视图。保留控件模型和值信号，检查触发控件与工作区坐标、缩放和列表滚动。语言旗帜从随包资源读取。
- 内嵌日志的显示缓冲与落盘记录分别管理。按 [桌面终端规则](../../SKILL.md#desktop)检查选区、上下文菜单和滚动位置，主题切换时重新着色已有记录。
- Qt 源码和成品分别检查实际控件行为。项目若同时提供无屏幕测试与演示截图，在无网络样例中核对布局和状态，再以目标平台窗口验证原生标题、下拉锚点及焦点。运行时、资源声明和打包步骤继续按 [Python 构建规则](../../../jobs-python/SKILL.md#cross-platform-packaging)。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
