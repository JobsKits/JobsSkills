---
name: jobs-product-readme
description: 编写、重整或核对 /Users/jobs/Documents/GitHub/JobsProds 下现有及新增产品的根 README.md，以及父目录产品总览。规定首次读者需要的产品亮点、分平台部署图、前后端架构和工具版本清单。嵌套 README 的格式继续使用 jobs-markdown-docs。
---

# JobsProds 产品 README

![Jobs出品，必属精品](https://picsum.photos/1500/400)

[toc]

---

## 🔥 <span id="前言">前言</span>

适用于 `/Users/jobs/Documents/GitHub/JobsProds` 下现有和未来产品的根 `README.md`。产品根 README 每次都按首次阅读来写。标题、列表、外链和图表的通用格式沿用 [Markdown 文档规范](../jobs-markdown-docs/SKILL.md)。

## 一、<span id="product-overview">产品根 README 的内容</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 前言用一句说明产品为谁解决什么问题。产品亮点一项一行，用 `- ` 输出无序列表。只列当前实际可用的功能。仍在规划的版本若影响理解，紧邻对应条目标明。沿用已有项目标志并限制尺寸。
- 部署按条目写清入口。对每个实际支持的平台或交付目标分别提供一张 [**Mermaid**](https://mermaid.js.org/) 流程图和就近部署文档链接。图按实际脚本分支标注前置条件、失败回退和成功出口。移动端打包或本地工具运行在适用时也按真实脚本图示。平台多时可用折叠面板，同时保持平台名称和入口链接可见。
- 「模块与核心流程」提供前端和后端架构图。前端图标注客户端、页面或业务层、API 及本地缓存。后端图标注服务入口、职责边界、数据库、消息及文件存储等真实组件，再保留最能解释产品的关键业务流程。无独立后端的单机产品说明实际本地数据流。
- 「依赖与运行条件」用紧凑表列出工具、直接依赖、精确锁定版本或最低版本、用途及声明链接。依赖多时按单元放表，在根文档列关键路径及锁文件。版本从源码、锁文件、构建配置或当前部署基线核对，区分最低要求、安装目标和实际运行值。未锁定项如实描述。许可及第三方来源链接到已有说明。
- 删除根文档内按日期排列的更新记录，以及「工程入口」「运行与验证」「维护边界」「历史与页面」等重复栏目。必要入口移到对应说明。历史、维护流程、完整测试结果和长表放在既有报告、部署或工程文档里，由对应段落的短链接承接。

## 二、<span id="portfolio-index">JobsProds 总览和交付核对</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 父目录总览让读者按产品定位找到各产品根 README。登记当前真实目录及产品状态，各平台图、版本表和具体功能说明归产品页面。
- 从实际脚本、当前生效的配置和代码确认所有平台与组件。已有 `.codegraph/` 时先用 CodeGraph 定位代码。核对官网构建、文档阅读版等是否读取 README 的图或锚点，保持有效引用或同步更新。
- 交付前检查根文档所有相对链接及锚点，解析图表并预览宽窄界面。更新父目录产品总览和命中受影响的入口。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
