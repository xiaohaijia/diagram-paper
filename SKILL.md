---
name: diagram-paper
metadata:
  version: "1.3.0"
description: 根据口述、文档、源码或数据库结构创建或修改 Mermaid 图表，自动选型并交付可编辑的 HTML。适用于流程图、泳道图、时序图、状态图、思维导图、时间轴、甘特图、实体关系图（ER）、类图、用户旅程图、任务看板、鱼骨图（因果图）、用例图、块图、架构图、饼图、XY 图（柱状图、折线图）、象限图、雷达图和 Git 分支图。仅需文字分析或统计仪表盘时不触发。
---

# Diagram Paper

先明确读者的问题。新绘或重新选型时，简述选图理由、面板安排和关键假设后自主完成。只在材料无法确认且缺失信息会改变结论时询问。尊重用户指定的格式、图种和修改范围。

## 按需查阅

- 修改或迁移已有图表，先按[修订原则](references/core/revision.md)核对差异。
- 从材料提取关系，按[信息分析](references/core/analysis.md)核实依据。从[选型索引](references/core/selection.md)进入选定图种的指南，按需查阅案例。有独立问题或主图过密时参考[多图编排](references/core/composition.md)。
- 统一[文案与布局](references/design/layout.md)和[视觉系统](references/design/visual-system.md)。生成 HTML 时按[输出规范](references/output/html.md)填充[母版](assets/template.html)。

## 交付

按[验收规范](references/quality/review.md)逐图检查，修正遮挡、裁切和关系歧义后复查。仅需源码时直接交付可独立渲染的 Mermaid。默认另存为一个 HTML，保留原稿与母版。在回复中附文件链接、阅读顺序或修改摘要、检查结果和联网提示，页面不放过程说明或验证日志。
