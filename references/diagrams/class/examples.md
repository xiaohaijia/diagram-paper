# 类图案例

## 媒体类型

用继承表达两种媒体共享的播放能力。

```mermaid
classDiagram
    class Media {
        +play()
    }
    class Audio
    class Video
    Media <|-- Audio
    Media <|-- Video
```

## 订单与明细

示例假定每个订单至少有一行，明细只在所属订单内存在。

```mermaid
classDiagram
    direction LR
    class Order {
        +String number
        +total()
    }
    class OrderLine {
        +int quantity
        +subtotal()
    }
    Order "1" *-- "1..*" OrderLine : 包含
```

## 消息投递接口

投递服务依赖抽象端口，邮件与短信提供两种实现。重试和回执顺序另用时序图。

```mermaid
classDiagram
    class Dispatcher {
        -Channel channel
        +dispatch()
    }
    class Channel {
        <<interface>>
        +send()
    }
    class EmailChannel {
        +send()
    }
    class SmsChannel {
        +send()
    }
    Dispatcher --> Channel : 持有
    Channel <|.. EmailChannel
    Channel <|.. SmsChannel
```
