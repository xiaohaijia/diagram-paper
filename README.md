# Diagram Paper

把一段口述、一份文档或一段项目代码交给 Agent，得到一份可编辑、可导出的 Mermaid 图表 HTML。Agent 根据读者想弄清的问题选图，复杂主题可以在同一页里分图讲清楚。所有图共用一套配色、排版和交互。

![企业采购审批示例，按需求与预算、授权审批、采购执行分组，展示退回调整与终止采购两条分支](docs/images/diagram-paper.png)

上图来自[流程图示例](showcase/01-flowchart.html)的第 4 张。下载仓库后，用浏览器打开 [tests/index.html](tests/index.html) 即可预览 24 个场景。预览缩略图已内嵌，交互页面需要联网加载 Mermaid，无需启动服务。

## 在 Codex 中安装

安装包解压后，将 `diagram-paper` 文件夹放到以下任一[官方支持的安装位置](https://developers.openai.com/codex/skills/)。

| 使用范围 | 安装后的入口文件 |
| --- | --- |
| 当前用户的所有项目 | `~/.agents/skills/diagram-paper/SKILL.md` |
| 仅目标仓库 | `<目标仓库>/.agents/skills/diagram-paper/SKILL.md` |

从源码安装时，仓库根目录就是技能目录。在 macOS 或 Linux 上可用以下命令只复制运行文件。已有同名目录时会停止，避免覆盖。

```sh
target="$HOME/.agents/skills/diagram-paper"
mkdir -p "$HOME/.agents/skills" &&
  mkdir "$target" &&
  cp -R SKILL.md agents assets references "$target/"
```

在 Codex 中输入 `$diagram-paper` 选择技能。若列表尚未更新，重启 Codex。升级时先备份本地改动，再用新版完整替换原目录，避免遗留旧文件。

## 试着画一张图

**从口述开始**。给出规则和边界，图种交给 Agent 选择。

> $diagram-paper 帮采购新人看懂审批流程。提交采购单后，预算不足就退回调整。预算充足时，不满一万元可直接下单，满一万元须经总监批准后下单，未获批准则终止采购。生成 HTML。

**从项目代码开始**。在本仓库里可以用内置样本复现这个问题。

> $diagram-paper 阅读 tests/inputs/export_queue.py，画出同一周报连续提交两次时，客户端、导出服务、队列和后台进程之间的交互。让我看清任务到底入队了几次。只画代码能证实的行为。

对照[报表导出验收页](tests/02-export.html)，第二次提交应返回已有任务号，队列只收到一次写入。

**修改已有图表**。指定要改的面板和保留范围。若原图已经满足要求，Agent 会指出对应位置并保留原稿。

> $diagram-paper 修改 tests/06-studio.html 的第二张图。已确认的预约至少提前 2 小时才能取消。保留其他规则和第一张图，另存为新的 HTML。

**一个主题有两个问题时**，可以指定阅读顺序。

> $diagram-paper 根据我给的预约规则，在同一份 HTML 中先画前台如何受理，再画一笔预约从创建到结束的状态变化。两个面板里的取消条件要一致。

## 二十种图怎么选

| 读者的问题 | 图种与语法 | 交互示例（下载后打开） |
| --- | --- | --- |
| 达到什么条件才需要审批？ | 流程图 `flowchart` | [注册、请假、退款、采购](showcase/01-flowchart.html) |
| 谁发起请求，谁在稍后通知结果？ | 时序图 `sequenceDiagram` | [取书、补件、支付回调](showcase/02-sequence.html) |
| 一张工单可以从当前状态转到哪里？ | 状态图 `stateDiagram-v2` | [取件、审校、维修](showcase/03-state.html) |
| 一项活动包含哪些工作？ | 思维导图 `mindmap` | [徒步、知识管理、阅读节](showcase/04-mindmap.html) |
| 试点经历了哪些阶段？ | 时间轴 `timeline` | [产品发布、开放日、城市书房](showcase/05-timeline.html) |
| 审核归谁负责，退回后交给谁？ | 泳道图 `swimlane-beta` | [快件、校对、报修](showcase/06-swimlane.html) |
| 哪些任务可并行，最早几号交付？ | 甘特图 `gantt` | [海报、社区书房、版本发布](showcase/07-gantt.html) |
| 一条记录能关联多少条其他记录？ | 实体关系图 `erDiagram` | [部门、借阅、选课](showcase/08-er.html) |
| 谁实现了接口，谁持有它的引用？ | 类图 `classDiagram` | [媒体、订单、消息投递](showcase/09-class.html) |
| 用户在哪个环节体验最差？ | 用户旅程图 `journey` | [咖啡自取、取书、维修](showcase/10-journey.html) |
| 现在还有哪些工作卡住了？ | 看板 `kanban` | [书房、刊物、布展](showcase/11-kanban.html) |
| 哪些因素可能导致同一个问题？ | 鱼骨图 `ishikawa-beta` | [取书慢、面包塌陷、包裹晚到](showcase/12-ishikawa.html) |
| 每类角色可以在系统里做什么？ | 用例图 `usecase-beta` | [自助借阅、活动报名、剧院订票](showcase/13-usecase.html) |
| 模块怎样排列，哪些区域共享？ | 块图 `block` | [自习室、借阅平台、编辑工作台](showcase/14-block.html) |
| 服务分属哪些环境，怎样连接？ | 架构图 `architecture-beta` | [馆藏服务、站点、影像归档](showcase/15-architecture.html) |
| 每一项占总数的多少？ | 饼图 `pie` | [入场、经费、借阅](showcase/16-pie.html) |
| 各类数量和逐期趋势如何？ | XY 图 `xychart` | [柱状、折线、柱线组合](showcase/17-xychart.html) |
| 按两条标准怎样确定优先级？ | 象限图 `quadrantChart` | [分工、投入、展品保护](showcase/18-quadrant.html) |
| 相同量表下各方案强在哪里？ | 雷达图 `radar-beta` | [试讲、营地、课程](showcase/19-radar.html) |
| 代码何处分叉、合回哪个分支？ | Git 分支图 `gitGraph` | [功能、修复、分批交付](showcase/20-gitgraph.html) |

柱状图、折线图和柱线组合均计为 XY 图。可从[场景 19–24](tests/index.html#fourth)检验这五种图的选型与跨图切换。

同一主题有多个问题时可以分面板展示。例如[社区图书馆](tests/18-library.html)用用例图说明角色能力，用架构图展示部署关系，用看板盘点开放准备。

## 在浏览器中使用

- **浏览**　拖动画布，滚轮缩放，按 `0` 适配窗口。多图时用左右方向键切换，按 `F` 进入沉浸模式，按 `Esc` 退出。
- **调整**　流程图可切换方向和 Dagre / ELK 布局。流程图、状态图和思维导图支持手绘外观。
- **编辑**　打开「源码」修改 Mermaid，预览随之更新。**刷新后会恢复初始内容**，关闭前请复制修改后的代码。
- **复用**　复制当前图的 Markdown、全部图的 Markdown 或当前图的纯代码。复制内容会移除母版专用的样式声明，外部编辑器按自己的主题渲染。需要保留页面外观时，可导出当前图的 SVG 或 3 倍 PNG。

母版使用 Mermaid 12.4.1。复制到外部编辑器前请确认其支持表中的语法，尤其是带 `-beta` 后缀的五种图。旅程图分值会保留在源码中，其他编辑器可能只显示表情。

## 仓库与维护

| 文件或目录 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 技能入口，定义使用场景、规范读取顺序和交付要求。 |
| [agents/](agents/) | Codex 中的显示名称、简介和默认提示词。 |
| [assets/](assets/) | 存放唯一运行母版 [template.html](assets/template.html)。 |
| [references/](references/) | 选型、图种、视觉、HTML 输出和验收规范。新增图种在 [diagrams/](references/diagrams/) 下扩展。 |
| [showcase/](showcase/) | 按图种组织的 20 个示例页面，覆盖 61 张图，与各图种的 `examples.md` 对应。 |
| [tests/](tests/) | 24 个场景、31 张图、[源码与数据库样本](tests/inputs/)和[边界与回归用例](tests/edge-cases.md)。 |
| [docs/](docs/) | 维护指南和 README 页面截图。 |

日常生成的文件可以放进本地 `output/`。扩展图种参考[维护指南](docs/extending.md)，打包和发布参考[版本记录](CHANGELOG.md)。
