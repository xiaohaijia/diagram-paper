# 扩展 Diagram Paper

仓库根目录就是 Diagram Paper 的技能目录，入口为 [SKILL.md](../SKILL.md)。新增图种时，在 [references/diagrams/](../references/diagrams/) 下扩展同一个技能。开发说明放在 `docs/`，展示页放在 `showcase/`，验收样本放在 `tests/`。

## 先判断是否需要新图种

先写下读者的问题，再写出换用最相近的现有图种会丢失什么信息。例如，“项目经历了哪些阶段”可以用时间轴表达。“哪些任务并行、持续几天、依赖谁”需要保留时长与依赖，单纯列出时间点会丢失关键信息。

| 变化 | 维护位置 |
| --- | --- |
| 已支持图种，增加一个行业案例 | 对应的 `examples.md` 和 `showcase/` 页面 |
| 两种图经常被误选 | [能力索引](../references/core/selection.md)补充对照，必要时调整[多图编排](../references/core/composition.md) |
| 标签裁切、颜色或导出有共性问题 | [视觉规范](../references/design/visual-system.md)和[运行母版](../assets/template.html) |
| 现有图种无法保留关键关系 | 新增图种目录，完成下面的规范、渲染和验收工作 |

## 新图种的最小结构

在 `references/diagrams/<id>/` 下维护两个文件。目录使用稳定的英文短名，代码块使用 Mermaid 原生语法名。例如 [sequence](../references/diagrams/sequence/) 对应 `sequenceDiagram`。

- [guide.md](../references/diagrams/sequence/guide.md) 说明适合回答的问题、与近似图种的边界、如何从材料提取关系、语法约束、视觉层级、常见错误和专属检查。通用规则通过链接复用。
- [examples.md](../references/diagrams/sequence/examples.md) 覆盖最小可用、典型和复杂场景。每例用二级标题命名，简述读者目标和取舍，提供一段可独立渲染的 Mermaid 代码。复杂案例要能说明什么时候值得拆图。

将新图种接入[能力索引](../references/core/selection.md)，给出问题、决定性关系、指南和案例链接。补充一个看似适合但应选其他图种的反例。同步 [SKILL.md](../SKILL.md) 的触发描述、[视觉层级](../references/design/visual-system.md)、[母版能力](../references/output/html.md)和 [README](../README.md) 的选型示例。

## 接入母版

先用[母版](../assets/template.html)锁定的 Mermaid 版本验证原生语法。若需要升级引擎，单独验证已有图种，避免把引擎变化与新图种的问题混在一起。

1. 在 `diagrams` 中登记 `[syntax, label, finish, sketch]`。依次填写原生语法名、中文显示名、SVG 处理函数和手绘支持标记。无需处理 SVG 时使用 `null`，手绘通过实测后再设为 `true`。
2. 检查 `detectDiagramMeta` 能否识别语法首词、注释和别名。仅在引擎确实接受别名时增加映射。能渲染但只显示通用标签“图表”时，先核对登记项。
3. 复用 `THEME_VARS`。若需调整生成的 SVG，在专属 `polish…(svg)` 中限定选择范围，复查文字和边界。旅程图在渲染前计算卡片宽度，第二个参数传入同一份任务与评分数据。流程图专用的 `polishFlow` 还控制角色样式、方向与布局，其他图种不要复用这个回调。
4. 检查 `render` 的布局配置、`syncToolbarState` 的可用操作，以及 `highlightMermaidLine` 和 `locateNodeInSource` 对新语法的表现。复制结果经 `portable` 处理后，应能在相同版本的原生 Mermaid 中直接渲染。

日常出图遵循[两处可写区域](../references/output/html.md)。图种扩展也沿用同一份页面结构，所有图共用工具栏、编辑器和导出逻辑。

检查专用布局是否被默认布局覆盖，例如泳道图应保留独立泳道。复制测试要区分图种语义，例如类图中的 `class` 定义必须保留。将复制结果放入未加载母版的同版本 Mermaid 中重绘，检查关键关系是否仍在。

## 用两组样本验收

**展示页验证画法。** 在 [showcase/](../showcase/) 新增 `NN-<id>.html`，沿用已有编号顺序。案例标题和代码逐一对应 `examples.md`。先看默认尺寸，再检查长标签、密集内容和窄屏。

**场景页验证选型。** 在 [tests/](../tests/) 加入一条不直接点名图种的真实问题，写明期望保留的关系与容易画错的地方。需要源码时将最小样本放在 [tests/inputs/](../tests/inputs/)。用 Skill 生成验收页，在[验收入口](../tests/index.html)补充输入、预期、链接和预览。另用一条近似需求验证 Agent 仍能选回已有图种。

母版有变化时，从新母版同步所有展示页和场景页，保留各自的标题与面板内容。除这两处外，各页应与母版相同。画面变化时更新相关缩略图与 README 截图。

按[验收规范](../references/quality/review.md)逐图检查，按[版本规则](../CHANGELOG.md)记录变更。

## 母版开发或升级

另做单图、多图、窄屏和含分组的实例测试。检查以下行为，并记录使用的环境、实际结果和未测项。

| 行为 | 预期 |
| --- | --- |
| 切页、方向键、目录 | 正文和标题同步，面板源码不串页 |
| 经典与手绘 | 仅在支持的图种显示切换按钮，切换后文字清晰且关系不变 |
| 缩放、拖动、居中、沉浸 | 操作后可恢复，工具栏不遮图 |
| 源码、定位、编辑、重置 | 逐键输入闭合符不重复，同名或包含关系的标签定位到对应行，还原仅作用于当前图 |
| 错误与恢复 | 行号在用户源码范围内，不显示内部样式。错误时禁止导出，修正后可恢复 |
| 方向与布局 | 适用图种能够切换，ELK 加载失败可保留默认布局 |
| 复制三种格式 | 代码可重新解析，面板顺序、标题与围栏正确，无母版角色声明 |
| SVG 和 PNG | 文件可打开，放大后导出不受视口裁切，文字、颜色与连线可见 |

验证使用临时文件，避免将调试页面、下载物和测试依赖写进正式 Skill。
