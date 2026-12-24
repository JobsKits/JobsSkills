---
name: jobs-javascript-typescript
description: JavaScript、TypeScript、Vue、React Native 和 uni-app 的主题与响应式组件，用于 Jobs 自维护应用与模板。
---

# Jobs JavaScript 与 TypeScript 开发规范

Web 由根属性与 CSS 自定义属性提供主题，Vue 与 uni-app 复用既有 computed、样式变量和模式事件。React Native 由宿主主题 Context 提供颜色，跟随 useColorScheme，并在主题改变时重算依赖颜色的样式与原生栏。保留组件属性及现有存储键。

按[目标端支持的主题](../jobs-gui/SKILL.md#theme-by-platform)校验模式。官网和其他 Web／H5 页遵循[网页三项主题规则](../jobs-gui/references/frontend/references/web-patterns.md#web-theme-modes)，首屏脚本和组件使用相同的取值与回退逻辑。颜色角色、系统跟随、已解析内容刷新及验证遵循[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。通过宿主设置逐项切换，再打开一个新页面核对结果。
