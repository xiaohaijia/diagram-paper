# 时序图案例

## 预约到店取书

读者想知道何时可以到店。用两条生命线区分申请、即时答复和稍后的主动通知。保留预约号的返回，不展开书店内部调拨。

```mermaid
sequenceDiagram
    participant Reader as 读者
    participant Store as 书店
    Reader->>Store: 预约新书
    Store-->>Reader: 返回预约号
    Note over Store: 新书到店并留存
    Store-)Reader: 通知到店取书
```

## 合同审批与补件

销售想知道谁需要补件。三方从发起人排到审批人，互斥结果放在同一个 alt 中。仅呈现本轮审查，材料退回后的重提另计。

```mermaid
sequenceDiagram
    participant Sales as 销售
    participant Legal as 法务
    participant Owner as 业务负责人
    Sales->>Legal: 提交合同草案
    alt 材料齐全
        Legal->>Owner: 送交审查意见
        Owner-)Sales: 通知审批结论
    else 缺少附件
        Legal-->>Sales: 列出待补材料
    end
```

## 订单支付与异步回调

开发人员要区分受理、到账和重复通知。示例只追踪已验签的成功回调。编号便于讨论消息顺序，分支表明重复通知仍需应答。省略支付工具内部的清算细节。

```mermaid
sequenceDiagram
    autonumber
    participant App as 客户端
    participant Order as 订单服务
    participant Pay as 支付平台
    participant Ledger as 账务服务
    App->>Order: 确认支付
    Order->>Pay: 创建支付单
    Pay-->>Order: 返回支付单号
    Order-->>App: 显示支付处理中
    Pay-)Order: 通知支付成功
    Order->>Ledger: 按交易号登记
    alt 首次入账
        Ledger-->>Order: 登记成功
        Order-)App: 通知订单已支付
    else 已处理
        Ledger-->>Order: 返回已有记录
    end
    Order-->>Pay: 确认收到通知
```
