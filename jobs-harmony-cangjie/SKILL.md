---
name: jobs-harmony-cangjie
description: 仓颉与 ArkUI 混合工程的主题、桥接接口及应用状态，用于 Jobs 自维护应用与模板。
---

# Jobs HarmonyOS 仓颉 开发规范

先确认颜色由仓颉还是 ArkUI 宿主管理。主题资源沿用实际渲染层的语义名，桥接继续传递既有类型和状态，在配置变化时使已挂载组件刷新。验证真实仓颉构建与 ArkTS 壳层的边界。

颜色角色、系统跟随、已解析内容刷新及验证遵循[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。通过宿主设置走完浅色、深色与跟随系统，再打开一个新页面核对结果。
