# 用例图案例

## 读者自助服务

读者在借阅系统外发起两个独立目标，两者之间没有先后约束。

```mermaid
usecase-beta
    direction LR
    actor Reader("读者")
    systemBoundary "借阅系统"
        Loan("借书")
        Renew("续借")
    end
    Reader -- Loan
    Reader -- Renew
```

## 活动报名与核销

对照参与者与工作人员各自能做的事。名单由双方查看，共用一个用例。

```mermaid
usecase-beta
    direction LR
    actor Guest("参与者")
    actor Staff("工作人员")
    systemBoundary "活动平台"
        Join("报名")
        List("查看名单")
        Verify("核销入场码")
    end
    Guest -- Join
    Guest -- List
    Staff -- List
    Staff -- Verify
```

## 订票的必需与可选能力

每次订票都要查余票，仅有优惠券时才可抵扣。用纵向布局为两条虚线的关系标签留出空间。若还需说明支付失败如何恢复，另画流程图。

```mermaid
usecase-beta
    direction TB
    actor Visitor("观众")
    systemBoundary "剧院售票"
        Book("订票")
        Check("查询余票")
        Coupon("用券抵扣")
    end
    Visitor -- Book
    Book ..> : include Check
    Coupon ..> : extend Book
```
