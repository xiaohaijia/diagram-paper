# Flowchart 案例

以下规则均为示例假设。每段代码可单独放进母版的一个面板。先确认读者的问题，再借鉴相近的表达方式。

## 用户注册流程

需求是向新用户介绍手机号注册的顺利路径。以账号创建成功为终点，沿水平方向读完五步。不展开重发验证码和已有账号的处理。若读者负责测试，应补画这些分支。

```mermaid
flowchart LR
    Start([开始注册]) --> Phone(填写手机号)
    Phone --> Verify(核验验证码)
    Verify --> Set(设置密码)
    Set --> Done([注册成功])

    class Start,Done anchor
```

## 企业请假审批

员工想知道主管同意与拒绝分别会发生什么。纵向排列提交、审核和结果，用一处分叉对照两个结局。拒绝是正常审批结果，无需用红色表达系统异常。

```mermaid
flowchart TD
    Start([提交请假申请]) --> Review(主管审核)
    Review --> Pass{批准请假？}
    Pass -->|是| Record(登记假期)
    Pass -->|否| Explain(反馈拒绝原因)
    Record --> Approved([请假生效])
    Explain --> Declined([申请未通过])

    class Start,Approved anchor
    class Pass decision
```

## 电商退款处理

售后人员需要区分资格不符、退款成功和渠道异常。以受理申请为起点，横向串起两道判断。仅在支付渠道明确失败时交给人工，转交即为本面板的责任边界。等待异步结果不等于失败。

```mermaid
flowchart LR
    Start([受理退款]) --> Eligible{符合条件？}
    Eligible -->|是| Refund(发起原路退款)
    Eligible -->|否| Reject([告知拒绝原因])
    Refund --> Result{渠道结果}
    Result -->|成功| Done([退款到账])
    Result -->|处理中| Wait([等待渠道通知])
    Result -->|失败| Manual([转人工处理])

    class Start,Done anchor
    class Eligible,Result decision
    class Wait warning
    class Manual danger
```

## 企业采购审批

采购经办人想确认何时需要加签、哪些申请可以下单。示例假设预算不足时退回，预算内不满一万元可直接下单，达到一万元须经总监批准。用阶段分组呈现责任转移，两条获准路径在下单处汇合。省略询价、到货和结算。

```mermaid
flowchart LR
    subgraph Apply [需求与预算]
        Start([提交采购单]) --> Budget{预算充足？}
    end
    subgraph Review [授权审批]
        Limit{满一万元？} -->|是| Sign{总监批准？}
    end
    subgraph Buy [采购执行]
        Order(采购下单) --> Done([订单已发出])
    end
    Budget -->|是| Limit
    Limit -->|否| Order
    Sign -->|是| Order
    Budget -->|否| Back([退回调整])
    Sign -->|否| Stop([终止采购])

    class Start,Done anchor
    class Budget,Limit,Sign decision
    class Back warning
```
