# 看板案例

## 书房开门准备

看清开门前还缺什么。每张卡只放在当前所在的一列。

```mermaid
kanban
  todo[待办]
    books[清点图书]
    sign[张贴借阅须知]
  done[已完成]
    key[领取钥匙]
```

## 刊物付印前的稿件

编辑需要知道哪篇稿子卡在作者确认。按稿件分卡，列名沿用编辑部的工作状态。

```mermaid
kanban
  drafting[撰写中]
    review[书评]
    travel[旅行随笔]
  editing[校对中]
    interview[人物专访]
  waiting[待作者确认]
    column[城市专栏]
  ready[可付印]
    letter[读者来信]
    preface[卷首语]
```

## 展览布场交班

交班时两套设备都要调试，用区域区分同名工作。若不同展厅的列定义也不同，按厅拆板。

```mermaid
kanban
  planned[待开工]
    east[东厅调音]
    signs[核对导览牌]
  active[施工中]
    west[西厅调音]
    lights[调整展柜灯光]
  blocked[等外部交付]
    glass[等展柜玻璃到货]
  inspect[待验收]
    film[入口屏试播]
    route[核对参观动线]
  accepted[已验收]
    seating[布置休息区]
```
