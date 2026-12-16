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
| 现在哪些工作在做、阻塞或完成 | 同一时点的工作项与所在列 | [看板 kanban](../diagrams/kanban/guide.md) | [开门准备与布展交班](../diagrams/kanban/examples.md) |
| 哪些因素可能导致这个问题 | 一个现象与分组的候选原因 | [鱼骨图 ishikawa-beta](../diagrams/ishikawa/guide.md) | [取书慢与包裹晚到](../diagrams/ishikawa/examples.md) |
| 系统面向哪些角色提供什么能力 | 参与者、目标与系统边界 | [用例图 usecase-beta](../diagrams/usecase/guide.md) | [借阅、报名与订票](../diagrams/usecase/examples.md) |
| 哪些模块并排，哪一层由它们共享 | 相对位置、分区与跨度 | [块图 block](../diagrams/block/guide.md) | [空间、平台与工作台](../diagrams/block/examples.md) |
| 服务部署在哪里，彼此如何连接 | 运行组件、分组和连接端点 | [架构图 architecture-beta](../diagrams/architecture/guide.md) | [网站与影像归档](../diagrams/architecture/examples.md) |
| 各项分别占同一总体的多少 | 互斥部分、数值与共同分母 | [饼图 pie](../diagrams/pie/guide.md) | [入场、支出与借阅](../diagrams/pie/examples.md) |
| 哪类数量更大，指标怎样变化 | 有序类别、数值与共同刻度 | [XY 图 xychart](../diagrams/xychart/guide.md) | [门店、报名与产量](../diagrams/xychart/examples.md) |
| 按两条标准分别落在哪个区域 | 双轴方向、阈值与分区策略 | [象限图 quadrantChart](../diagrams/quadrant/guide.md) | [分工、投入与保护](../diagrams/quadrant/examples.md) |
| 各方案在哪些维度占优 | 同一量表、同一组维度与多组评分 | [雷达图 radar-beta](../diagrams/radar/guide.md) | [试讲、营地与课程](../diagrams/radar/examples.md) |
| 哪次提交从哪里分出，又合到哪里 | 父提交、分支与合并方向 | [Git 分支图 gitGraph](../diagrams/gitgraph/guide.md) | [功能、修复与交付](../diagrams/gitgraph/examples.md) |

## 近似需求怎么选

- 同一批退款单，盘点当前进度用看板，推算最早完成日期用甘特图，解释一张单能否重试用状态图。
- 分析退款慢的可能原因用鱼骨图，梳理退款政策的章节用思维导图，按条件逐步定位问题用流程图。
- 客服和财务能做什么看用例图，双方如何交接看泳道图，支付平台何时回调看时序图。
- 从源码看架构时，逻辑分区用块图，运行服务连接用架构图，接口实现用类图，表间约束用实体关系图。
- 看支出占比用饼图，各部门支出比大小用 XY 图的柱状图，按月看变化用折线图。柱与线同属 XY 图。
- 按投入和收益分区用象限图，按多个同向评分比较方案用雷达图。没有量表和数值时不编造评分。
- 回顾发布节点用时间轴，追踪提交分叉和合并用 Git 分支图，说明发布审批步骤用流程图。

删掉哪种关系会改变答案，就优先保留它。两个视角分别回答独立问题时参考[多图编排](composition.md)。

## 边界

用户指定表外图种时，说明能力边界和替代方案的损失，征得同意后再替换。例如，用户要求箱线图时，仅用柱状图展示均值会丢失四分位数和离群值。缺失的语义决定结论时，暂不生成替代图。
