---
name: jobs-harmony-arkts
description: ArkTS 和 ArkUI 的资源、宿主颜色模式及页面刷新，用于 Jobs 自维护应用与模板。
---

# Jobs HarmonyOS ArkTS 开发规范

将颜色角色接入工程现有主题资源或 ArkTS 色表，默认和深色资源使用同一资源名。沿用宿主配置变化与已有响应式状态，避免各页面缓存启动颜色。手绘、位图与脱离组件树的对话框另外核对刷新。

颜色角色、系统跟随、已解析内容刷新及验证遵循[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。通过宿主设置走完浅色、深色与跟随系统，再打开一个新页面核对结果。
