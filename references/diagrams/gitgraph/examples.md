# Git 分支图案例

## 搜索功能合入主干

从初版切出搜索分支，回到主干后执行合并，标签落在合并提交上。

```mermaid
gitGraph
    commit id: "初版"
    branch search
    commit id: "索引"
    checkout main
    merge search id: "合入" tag: "v1.1"
```

## 修复期间主干继续开发

修复分支从基线切出。主干更新文档后，修复分支补充测试再合回。

```mermaid
gitGraph
    commit id: "基线"
    branch fix
    commit id: "修复"
    checkout main
    commit id: "文档"
    checkout fix
    commit id: "测试"
    checkout main
    merge fix id: "发布" tag: "v2.1"
```

## 双分支分批交付

导入和导出都从起点分出，先收导入再收导出。跨多个版本时可按发布窗口拆图，标明共同起点。

```mermaid
gitGraph
    commit id: "起点"
    branch import
    commit id: "读取"
    checkout main
    branch export
    commit id: "写出"
    checkout main
    merge import id: "导入"
    checkout export
    commit id: "校验"
    checkout main
    merge export id: "导出" tag: "v3.0"
```
