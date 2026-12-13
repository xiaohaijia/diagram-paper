# 状态图案例

## 快递柜取件

从包裹入柜追踪到取走。状态写包裹的处境，边写触发事件。示意范围只含正常取件，不推断超时规则。

```mermaid
stateDiagram-v2
    direction LR
    state "待取件" as Ready
    state "已取件" as Taken
    [*] --> Ready
    Ready --> Taken : 凭码取走
    Taken --> [*]
```

## 文章审校与发布

编辑想看退修后能否再次送审。把首次编辑和退修后的编辑合为同一草稿状态，回边标出退修原因。发布并未结束生命周期，仍然可以归档。

```mermaid
stateDiagram-v2
    direction LR
    state "草稿" as Draft
    state "待审校" as Review
    state "已发布" as Published
    state "已归档" as Archive
    [*] --> Draft
    Draft --> Review : 提交
    Review --> Draft : 退修
    Review --> Published : 审校通过
    Published --> Archive : 下架归档
    Archive --> [*]
```

## 维修工单生命周期

客服关注受理、取消、维修和结案。示例约定只能在接单前取消，验收未通过时回到维修中。用复合状态容纳内部返工，外层只展示工单的大阶段。

```mermaid
stateDiagram-v2
    state "待接单" as Pending
    state "已取消" as Cancelled
    state "已结案" as Closed
    state "服务中" as Service {
        state "维修中" as Repair
        state "待验收" as Check
        [*] --> Repair
        Repair --> Check : 维修完成
        Check --> Repair : 验收未通过
    }
    [*] --> Pending
    Pending --> Cancelled : 撤销申请
    Pending --> Service : 工程师接单
    Check --> Closed : 验收通过
    Closed --> [*]
    Cancelled --> [*]
```
