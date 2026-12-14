---
name: jobs-android-java
description: Android Java 原生 View、主题资源、生命周期及已创建控件的外观更新，用于 Jobs 自维护应用与模板。
---

# Jobs Android Java 开发规范

先定位应用 Theme、资源限定目录和宿主的主题管理器。自定义语义角色集中在配对的 values/colors.xml、values-night/colors.xml 或现有 Java 色表。View 使用其当前 Context 的资源，复用已有模式与配置变更分发，手绘 Paint 或缓存 Drawable 在生效配置改变后更新。

颜色角色、系统跟随、已解析内容刷新及验证遵循[全局语义色](../jobs-gui/SKILL.md#semantic-theme-colors)。通过宿主设置走完浅色、深色与跟随系统，再打开一个新页面核对结果。
