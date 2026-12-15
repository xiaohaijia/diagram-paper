# 块图案例

## 自习室分区

按平面示意保留左右关系和横跨两区的共享空间，块宽不表示实际面积。

```mermaid
block
    columns 2
    silent["安静区"] groupA["讨论区"]
    hall["公共门厅"]:2
```

## 借阅平台的模块层次

两个入口共用中间层，底层分成目录和借阅记录。只表达分区，无需连线。

```mermaid
block
    columns 2
    reader["读者端"] desk["馆员端"]
    serviceLayer["共享借阅服务"]:2
    catalog["馆藏目录"] history["借阅记录"]
```

## 编辑工作台布局

左栏放素材，中间两列留给编辑器，右栏放审校工具。若要解释工具栏中各按钮的层级，可单独展开。

```mermaid
block
    columns 4
    nav["全局导航"]:4
    library["素材库"] editor["正文编辑器"]:2 review["审校工具"]
    clips["剪贴板"] space:2 log["修订记录"]
    status["文档状态栏"]:4
```
