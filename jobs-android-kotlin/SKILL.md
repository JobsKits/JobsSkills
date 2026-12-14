---
name: jobs-android-kotlin
description: Android Kotlin 的 View 或 Compose 主题、资源和状态观察，用于 Jobs 自维护应用与模板。
---

# Jobs Android Kotlin 开发规范

View 按宿主 Context 消费配对资源。Compose 从既有 MaterialTheme.colorScheme 或 CompositionLocal 获取语义色，由根组合传入当前模式。保留页面预览、重组及状态恢复行为，核对系统夜间配置随界面更新。

颜色角色、系统跟随、已解析内容刷新及验证遵循[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。通过宿主设置走完浅色、深色与跟随系统，再打开一个新页面核对结果。
