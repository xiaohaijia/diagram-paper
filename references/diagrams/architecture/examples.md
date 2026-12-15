# 架构图案例

## 馆藏服务与数据库

只确认两个组件相连，保留无向连接。

```mermaid
architecture-beta
    service catalog(server)[馆藏服务]
    service db(database)[馆藏库]
    catalog:R -- L:db
```

## 网站访问与存储

外部入口向站点发起访问，站点与内容库的连接位于同一部署组内。

```mermaid
architecture-beta
    group site(cloud)[站点环境]
    service web(internet)[公网入口]
    service app(server)[站点服务] in site
    service db(database)[内容库] in site
    web:R --> L:app
    app:R -- L:db
```

## 影像归档的跨组连接

采集端与归档端分别部署。保留跨组传输方向和各自的存储连接，若需解释转码重试顺序则另补时序图。

```mermaid
architecture-beta
    group field(cloud)[采集区]
    group archive(cloud)[归档区]
    service ingest(server)[采集服务] in field
    service spool(disk)[本地暂存] in field
    service store(server)[归档服务] in archive
    service indexdb(database)[索引库] in archive
    service files(disk)[归档卷] in archive
    ingest:B -- T:spool
    ingest:R --> L:store
    store:B -- T:indexdb
    store:R -- L:files
```
