# GUI 的 CI 与实屏验收

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、本地化、平台行为与产物身份](#gui-ci)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 涉及本地化文案、原生控件、屏幕会话或交互自动化时使用。工作流本身遵循 [GitHub Actions 规范](../../../jobs-github-actions/SKILL.md)。

## 一、<span id="gui-ci">本地化、平台行为与产物身份</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 面向本地化界面的断言按固定语义key经产品国际化API生成完整期望文案（含格式／标点），对中文和英文做真实对照；稳定标识不翻译，不能以锁死CI语言或弱化文本匹配掩盖问题。
- 凭据／外设／GUI 会话缺失时标明边界，不把假命令、假设备或编译通过写成真实操作验收。
- Win32、窗口控件／字体尺寸、注册表、文件身份、桌面会话与架构相关测试须有真实目标证据；托管 runner 非交互测试不证明 Explorer 菜单、ARM 桌面或真实 SDK／设备业务通过。平台条件跳过须出现在交付说明中。
- 无图形会话、权限或硬件时不冒称桌面／设备验收。
- 涉及前台／时序的测试失败时，核对真实Scene状态、宿主初始化差异及实屏权限窗口；保持二进制和断言不变做有界环境对照，只处理本任务应用并恢复设置，不把弹窗造成的inactive直接归为业务缺陷。
- 同提交 App 制品的实屏身份须覆盖实际代码载体。Debug App 若使用独立 `.debug.dylib`，主可执行文件可能只是启动 stub；同时核对主文件和代码 dylib 的平台／架构及安装前后 SHA，不能只凭 stub 相同认领代码一致。整包以官方 artifact 摘要校验，资源与运行验证继续绑定同一提交。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
