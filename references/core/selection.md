# 能力索引与选型

用户指定支持的图种时沿用该选择。若指定图种无法表达关键事实，说明损失并征得同意后再换图。未指定时按读者的问题选型，避免仅凭“流程”等关键词判断。

| 读者要回答的问题 | 决定性的关系 | 规范入口 | 参考案例 |
| --- | --- | --- | --- |
| 下一步做什么，条件如何影响结果 | 动作、分支与合流 | [流程图 flowchart](../diagrams/flowchart/guide.md) | [审批与退款](../diagrams/flowchart/examples.md) |
| 谁在什么时候给谁发送了什么 | 有顺序的跨主体交互 | [时序图 sequenceDiagram](../diagrams/sequence/guide.md) | [从预约到支付回调](../diagrams/sequence/examples.md) |
| 对象可以从当前状态转到哪里 | 对象、事件与合法转换 | [状态图 stateDiagram-v2](../diagrams/state/guide.md) | [审校与维修](../diagrams/state/examples.md) |
| 一个主题包含哪些部分 | 层级、分类与从属 | [思维导图 mindmap](../diagrams/mindmap/guide.md) | [知识管理与活动策划](../diagrams/mindmap/examples.md) |
| 这件事经历了哪些阶段 | 时期、里程碑与事件 | [时间轴 timeline](../diagrams/timeline/guide.md) | [开放日与项目历程](../diagrams/timeline/examples.md) |
| 每一步归谁负责，何时移交 | 责任主体与交接 | [泳道图 swimlane-beta](../diagrams/swimlane/guide.md) | [校对与报修](../diagrams/swimlane/examples.md) |
| 哪些工作并行，最早何时交付 | 工期、日历与依赖 | [甘特图 gantt](../diagrams/gantt/guide.md) | [筹备与发布](../diagrams/gantt/examples.md) |
| 一条记录能关联几条其他记录 | 实体、键与基数 | [实体关系图 erDiagram](../diagrams/er/guide.md) | [借阅与选课](../diagrams/er/examples.md) |
| 类型有哪些职责，如何继承或依赖 | 类、接口、成员与静态关系 | [类图 classDiagram](../diagrams/class/guide.md) | [媒体与消息接口](../diagrams/class/examples.md) |
| 用户在哪一步体验最差 | 阶段、任务、角色与体验分 | [用户旅程图 journey](../diagrams/journey/guide.md) | [自取与维修](../diagrams/journey/examples.md) |

## 近似需求怎么选

以退款为例，客服与财务怎样交接看泳道，支付平台何时回调看消息顺序，一张退款单能否重试看状态。表约束看实体关系，接口实现看类。按问题判断，不能只凭材料来自源码就选图。

删掉哪种关系会改变答案，就优先保留它。两个视角分别回答独立问题时参考[多图编排](composition.md)。

## 边界

用户指定表外图种时，说明边界和替代表达的损失。例如泳道图可以表示责任交接，但无法完整替代用例图表达系统边界和角色能力。存在可用替代时先推荐并征得同意。缺失的语义决定结论时，暂不生成替代图。
