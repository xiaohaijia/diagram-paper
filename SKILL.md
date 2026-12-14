---
name: diagram-paper
metadata:
  version: "1.1.0"
description: 将口述、文档、项目源码或数据库结构画成 Mermaid 图表，或修改已有图表。按阅读目标选择流程图、泳道图、时序图、状态图、思维导图、时间轴、甘特图、实体关系图（ER）、类图或用户旅程图。适合梳理业务交接、排期依赖、静态结构和体验变化，默认交付可编辑的 HTML。仅需文字分析、统计图或数据看板时不触发。
---

# Diagram Paper

先确定读者看完要能回答什么。新绘或重新选型时，简述选型理由、面板安排和关键假设，随后自主完成。仅在缺失信息会影响关键结论且无法从材料确认时询问。用户明确要求只给代码、只改指定部分或保留原格式时，遵循其要求。

## 按当前决策读取

- 修改、转换或迁移已有图表时，先按[修订原则](references/core/revision.md)核对差异与保留范围。要求已满足时，无需改写。
- 从材料、项目或口述中提取关系时，参考[信息分析](references/core/analysis.md)。真实项目中的每一条关键关系都应有依据。
- 用[能力索引](references/core/selection.md)确认适用范围和图种，按需读取对应指南与案例。
- 遇到多个阅读目标或主图过密，参阅[多图编排](references/core/composition.md)。
- 图表共用[视觉系统](references/design/visual-system.md)、[文案与排版](references/design/typography.md)和[布局原则](references/design/layout.md)。图种指南补充语义与语法，颜色参数以母版为准。
- 生成 HTML 时按 [HTML 输出规范](references/output/html.md)填充[唯一母版](assets/template.html)。交付前按[验收规范](references/quality/review.md)核对内容与成品。

## 交付

默认交付一个 HTML，保留原始材料与母版。附可打开的文件链接，提示需联网加载引擎，简述阅读顺序或本次修改、关键假设和检查结果。不要把内部选型过程、验证日志或示例占位内容写入页面。
