# Git 分支图 · gitGraph

## 选型与取材

保留提交之间的父子关系、分叉、合并和标签时使用。只要发版日期用[时间轴](../timeline/guide.md)，描述提审、测试和部署条件用[流程图](../flowchart/guide.md)。

区分分支策略示意和仓库实况。实况可用 `git log --graph --decorate --oneline --all` 查看范围，用 `git log --parents` 核对父提交。当前分支引用无法证明历史分支名，不能从提交日期猜测合并。快进、压缩合并或变基后不虚构双亲提交。

## 语法与布局

首行写 `gitGraph`。默认分支为 `main`，先写 `commit id: "初版"`。`branch search` 从当前提交分叉并自动切换，`checkout main` 回到主干，`merge search id: "合入" tag: "v1.1"` 将 search 合入当前分支。标签紧跟所标记的提交。

提交 ID 保持简短且全图唯一，合并也显式命名。实况优先用能唯一识别提交的短哈希。分支名包含斜杠等特殊字符时可加双引号，合并或切回时沿用同名。真实主干名不同且需映射为 main 时说明映射关系。分支过多时按发布窗口拆分，保留可衔接的共同提交。

## 专属检查

沿每条线核对分叉起点、当前分支、合并的两个父提交与标签落点。不要把水平间距解读成经过时间。检查斜排提交名和分支名，无交叠或裁切。

[三个案例](examples.md) · [官方语法](https://mermaid.js.org/syntax/gitgraph.html)
