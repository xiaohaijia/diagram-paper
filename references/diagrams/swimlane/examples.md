# 泳道图案例

## 交接快件

突出从柜台到配送员的一次交接。每个动作只出现一次。

```mermaid
swimlane-beta LR
    subgraph Desk [柜台]
        Scan[登记快件]
    end
    subgraph Courier [配送员]
        Take[接收快件]
        Send[出发配送]
    end
    Scan --> Take
    Take --> Send
```

## 出版校对

作者提交书稿，编辑统一把关，排版员只接收通过稿。角色横向并列便于观察谁能退回。

```mermaid
swimlane-beta TB
    subgraph Writer [作者]
        Submit[提交书稿]
        Revise[修正书稿]
    end
    subgraph Editor [编辑]
        Review{校对通过？}
    end
    subgraph Layout [排版员]
        Typeset[开始排版]
    end
    Submit --> Review
    Review -->|退修| Revise
    Revise --> Review
    Review -->|通过| Typeset
```

## 设备报修

服务台初判，现场组维修，使用人确认。未修复时直接回到现场组。若需说明诊断方法，可独立展开维修细节。

```mermaid
swimlane-beta TB
    subgraph User [使用人]
        Report[报修]
        Verify{恢复正常？}
        Close[确认完成]
    end
    subgraph Desk [服务台]
        Assign[确认故障并派单]
    end
    subgraph Tech [现场组]
        Repair[检修设备]
    end
    Report --> Assign
    Assign --> Repair
    Repair --> Verify
    Verify -->|否| Repair
    Verify -->|是| Close
```
