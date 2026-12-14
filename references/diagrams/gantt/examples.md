# 甘特图案例

## 海报交付

自然日连续排期。设计用两天，校对一天，交付标记落在校对完成的时点。

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    tickInterval 1day
    todayMarker off
    section 制作
    设计 :design, 2026-06-01, 2d
    校对 :proof, after design, 1d
    交付 :milestone, send, after proof, 0d
```

## 社区书房开放

布展必须同时等选址和招募结束。两项准备工作在 5 月 2 日至 5 日之间重叠。

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    tickInterval 1day
    todayMarker off
    section 筹备
    选址 :site, 2026-05-01, 4d
    招募 :staff, 2026-05-02, 5d
    section 开放
    布展 :setup, after site staff, 3d
    对外开放 :milestone, openDay, after setup, 0d
```

## 版本发布排期

按自然日排期。开发与文案共享方案，联调和校稿均通过后验收。若继续细分测试用例，另画细节图并保留验收起点。

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %m/%d
    tickInterval 1day
    todayMarker off
    section 设计
    方案确认 :plan, 2026-09-28, 2d
    section 工程
    开发 :dev, after plan, 5d
    联调 :integration, after dev, 2d
    section 内容
    帮助文档 :manual, after plan, 3d
    校稿 :proof, after manual, 2d
    section 交付
    联合验收 :review, after integration proof, 2d
    正式发布 :milestone, launch, after review, 0d
```
