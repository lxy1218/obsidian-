---
笔记版本: "1.0"
创建时间: 2026-11-01
修订时间: 2026-11-02
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 ELASTICSEARCH + KIBANA

1、集强大的产品和功能于一身
Elasticsearch 和 Kibana 都是在免费开源的基础上构建而成的，适用于各种各样的用例，从日志开始，到您能想到的任何项目，无一不能胜任。
Elastic 的丰富功能（诸如 Machine Learning、安全和 Reporting）更加凸显了其巨大价值；
此外，由于这些功能是专门针对 Elastic 开发的，所以只有 Elastic 才能提供。

2、两张产品卡片

|组件|官方定义|核心含义|
|---|---|---|
|**Elasticsearch**|Elasticsearch 是一个基于 JSON 的分布式搜索和分析引擎。|存储和搜索引擎，数据以 JSON 文档形式存储，支持分布式水平扩展|
|**Kibana**|Kibana 可以让您的数据变得有形有样，是一个可扩展的用户界面。|可视化 Web 界面，搜索、分析、展示 ES 里的数据|

3、官方网址
https://www.elastic.co/cn/elastic-stack?elektra=home&storm=stack

## 1.1 EFK 与 ELK 的命名区别

- **ELK** = Elasticsearch + Logstash + Kibana（早期三件套）
- **EFK** = Elasticsearch + **F**ilebeat + Kibana（现在的主流叫法）

> 课程章节标题用的是 **EFK**，说明采集端用的是 Filebeat 而不是 Logstash—— 更轻量，和前面讲 Telegraf 轻量采集的思路一致。

## 1.2 Elasticsearch 核心概念

|概念|解释|
|---|---|
|分布式|多台节点组成集群，数据分片存储，自动高可用|
|JSON 文档|每条日志是一个 JSON 对象，不像传统数据库要建表|
|倒排索引|核心原理 —— 不是按文档找词，而是按词找文档，实现毫秒级全文搜索|
|REST API|所有操作通过 HTTP/JSON 接口完成，方便集成|

> 对比 InfluxDB：InfluxDB 是为时序数据优化的（按时间列压缩），ES 是为全文搜索优化的（按关键词建倒排索引）。

## 1.3 Kibana 的核心能力

|能力|运维场景|
|---|---|
|Discover|日志全文搜索、过滤、导出|
|Dashboard|可视化大盘（日志量趋势、错误分布、设备排行）|
|Lens|拖拽式做图表，不用写查询语句|
|Machine Learning|自动检测日志异常（比如某台设备突然刷大量错误日志）|
|Reporting|定时导出 PDF 报表|

## 1.4 开源版 vs 商业版

|版本|包含功能|费用|
|---|---|---|
|开源版（Basic）|Elasticsearch + Kibana 核心搜索、可视化|免费|
|商业版（Platinum/Enterprise）|机器学习、安全告警、报表、高级权限管控|收费订阅|

> 课程实验用的是开源版，够做日志采集、搜索、基础可视化了。

## 1.5 与前面 TIG 栈的关系

```
监控指标（数值）：Telegraf → InfluxDB → Grafana
日志分析（文本）：Filebeat → Elasticsearch → Kibana
```

两套栈互补：指标看趋势，日志查细节。网络故障排查时通常先看 Grafana 发现哪台设备异常，再去 Kibana 搜那台设备的日志找根因。

# 2 Elasticsearch（做日志数据库）

1、官方网址
https://www.elastic.co/cn/elastic-stack?elektra=home&storm=stack

2、Elasticsearch介绍

| 原文                                  | 中文释义                     |
| ----------------------------------- | ------------------------ |
| 解决各种用例，超快无比                         | 核心卖点：全场景搜索 + 高性能         |
| 无论您正在查找来自特定 IP 地址的活动                | 用例 1：安全分析 —— 按 IP 搜索访问记录 |
| 还是正在分析交易请求数量为何突然飙升                  | 用例 2：运维监控 —— 分析请求量突增原因   |
| 或者正在方圆一公里内搜寻美食店                     | 用例 3：本地生活 —— 地理位置搜索      |
| 我们尝试解决的这些问题归根结底都是搜索                 | 本质：所有问题的底层都是搜索问题         |
| 通过 Elasticsearch，您可以轻松地存储、搜索和分析大量数据 | 核心能力：海量数据的存储 + 搜索 + 分析   |

3、应用场景

|界面元素|含义|
|---|---|
|**Create deployment**|Elastic Cloud（云托管版）创建部署入口|
|Elastic Enterprise Search|企业搜索产品（站内搜索、文档搜索）|
|Elastic Observability|可观测性产品（日志、指标、APM 统一监控）|
|Elastic Security|安全分析产品（SIEM，安全事件分析）|
|Elastic Stack|基础版（开源全家桶）|
|**Machine Learning**|机器学习模块（异常检测、智能告警）|
|**Deployments**|云部署实例列表（gcp-ml-1 等集群节点）|

## 2.1 Elasticsearch 的本质：分布式搜索引擎

这页用三个生活 / 运维场景讲透了 ES 的核心定位：

- 它不是传统数据库，**核心是搜索**—— 所有数据最终都服务于 "快速查找"
- 它不只是日志工具，是通用的**大规模数据搜索与分析引擎**
- 运维场景下，网络日志、设备配置、告警事件都可以存在 ES 里做秒级检索

## 2.2 四大产品线（Elastic 全家桶）

右侧截图展示了 Elastic 的四大产品方向，对应不同运维场景：

|产品线|对应运维场景|课程关联|
|---|---|---|
|**Elastic Observability**|日志、指标、链路追踪统一可观测|本章节 EFK 日志分析属于这条线|
|Elastic Security|安全审计、入侵检测、威胁分析|网络安全审计场景|
|Elastic Enterprise Search|企业内部文档、知识库搜索|配置文档、知识库检索|
|Elastic Stack|基础开源版|课程实验用的就是这个|

> 课程只用到 Elastic Stack 的基础日志功能，其他产品线是生产环境的延伸方向。

## 2.3 为什么日志分析要用 ES 而不是普通数据库

| 对比维度  | 传统关系型数据库（MySQL）              | Elasticsearch     |
| ----- | ---------------------------- | ----------------- |
| 全文搜索  | 模糊查询 `LIKE '%error%'` 慢，无法索引 | 倒排索引，毫秒级全文检索      |
| 日志数据量 | 千万级就慢，需要分库分表                 | 亿级日志毫秒响应，天然分布式    |
| 结构化程度 | 强 schema，表结构固定               | 半结构化 JSON，日志格式随便变 |
| 实时分析  | 需要聚合查询，性能差                   | 内置聚合分析，秒级统计       |
| 运维成本  | 主从复制、读写分离复杂                  | 集群自动分片、自动副本       |

## 2.4 与网络运维场景的结合

结合课程 NetDevOps 方向，ES 最典型的三个用法：

1. **网络设备日志集中分析**：交换机 / 路由器 syslog 全部进 ES，Kibana 搜接口错误、协议 down 日志
2. **配置变更审计**：设备配置文件存 ES，搜索 "谁改了 SNMP 配置"
3. **告警事件关联**：网络告警 + 服务器日志 + 应用日志跨系统关联分析根因

# 3 KIBANA（做图形展示）

1、官方网址
https://www.elastic.co/cn/elastic-stack?elektra=home&storm=stack

2、KIBANA介绍

| 原文                        | 中文释义                           |
| ------------------------- | ------------------------------ |
| 实时互动                      | 核心特点：交互式探索，不是静态报表              |
| 在 Kibana 中通过炫酷的可视化来探索您的数据 | 定位：数据可视化与探索平台                  |
| 从华夫饼图到热点图，再到时序数据分析，应有尽有   | 图表类型丰富：饼图、热力图、时序折线图等全覆盖        |
| 针对多样化数据源使用预配置仪表板          | 预置了很多开箱即用的仪表盘模板                |
| 创建实时演示文稿以突出显示 KPI         | 支持实时大屏 / 演示模式，展示关键指标           |
| 使用单一 UI 来管理您的部署           | 不只是看数据，还能在一个界面里管理整个 Elastic 集群 |

| 图表类型                  | 图中位置 | 运维用途              |
| --------------------- | ---- | ----------------- |
| 饼图（Visitors by OS）    | 右上   | 统计各类事件占比（如错误类型分布） |
| 数字指标卡片（5,584.5）       | 中间   | 关键 KPI 实时数值       |
| 折线图（Traffic Overtime） | 左下   | 日志量随时间变化趋势        |
| 热力图（Heatmap）          | 右下   | 时段 × 维度的密集程度分析    |
| 桑基图（Sankey）           | 最下方  | 流量 / 连接流向分析（源→目的） |
| 地图（World map）         | 最右下  | 按地理位置分布的数据可视化     |

## 3.1 Kibana 的五大核心功能

|功能模块|作用|对应运维场景|
|---|---|---|
|**Discover**|原始日志搜索、过滤、导出|故障排查时搜设备错误日志|
|**Visualize**|拖拽式创建各种图表|做日志量趋势、错误分布图表|
|**Dashboard**|多个图表组合成大盘|网络运维监控总览大屏|
|**Lens**|智能拖拽生成图表|不用写查询语句，拖字段就出图|
|**Management**|管理索引、快照、用户权限|运维 ES 集群本身|

## 3.2 Kibana vs Grafana 对比（课程两个可视化工具的关系）

这是学习时最容易混淆的点：

|对比维度|Grafana|Kibana|
|---|---|---|
|数据源|时序数据库为主（InfluxDB、Prometheus）|Elasticsearch 为主|
|核心场景|指标监控、性能曲线、容量规划|日志搜索、全文分析、事件排查|
|查询方式|PromQL/SQL（聚合计算）|KQL（Kibana Query Language，关键词过滤）|
|交互方式|看趋势、看阈值告警|搜日志、钻取详情、关联分析|
|对应栈|TIG（Telegraf+InfluxDB+Grafana）|EFK（Filebeat+Elasticsearch+Kibana）|

> 一句话：**Grafana 看 "数"，Kibana 查 "日志"**。网络故障排查时先看 Grafana 发现异常设备，再去 Kibana 搜那台设备的日志找原因。

## 3.3 桑基图在网络运维中的特殊价值

左侧截图里的 Sankey（桑基图）是网络场景特别有用的图表：

- 展示流量 / 连接从 "源" 到 "目的" 的流向和带宽占比
- 可以直观看到哪个网段流量最大、哪条链路最拥塞
- 对应网络流量分析、ACL 命中统计等场景

## 3.4 课程实验中的 Kibana 用法预告

后续实验应该会用到：

1. **Discover**：搜 Cisco 设备 syslog，按接口 /severity 过滤
2. **Dashboard**：做一个网络日志大盘 —— 日志量趋势、错误级别分布、Top N 设备
3. **KQL 查询**：用 `severity:error AND hostname:switch-01` 快速定位问题

## 3.5 总结：EFK 三件套的分工

```
Filebeat（采集端）：部署在服务器旁，收集设备 syslog 日志，转发给 ES
    ↓
Elasticsearch（存储+搜索）：存日志，建倒排索引，提供毫秒级全文检索
    ↓
Kibana（可视化）：Web 界面，搜索日志、做图表、展示大盘
```

这就是日志分析的完整闭环，和前面 TIG 指标监控形成互补。

# 4 数据采集，Filebeat（做采集日志）

1、官方网址
https://www.elastic.co/cn/elastic-stack?elektra=home&storm=stack

2、数据采集

|原文|中文释义|
|---|---|
|从所有数据源采集数据|采集层定位：全数据源接入 ES|
|所有工作最开始都是要将数据导入到 Elasticsearch 中|数据进入 ES 是第一步|
|既可使用 Beats 采集来自应用和基础设施的指标|Beats：轻量采集，部署在边缘机器上|
|也可使用 Logstash 从第三方数据存储库中提取数据|Logstash：重型管道，做复杂数据处理|
|解析、充实、匿名化，还有更多|采集层不只是转发，还能做数据清洗、富化、脱敏|

3、两张产品卡片

| 组件           | 官方定义                                  | 核心特点                                |
| ------------ | ------------------------------------- | ----------------------------------- |
| **Beats**    | Beats 是一个面向轻量型采集器的平台，这些采集器可从边缘机器发送数据。 | 轻量 Agent，Go 语言编写，资源占用极低，部署在每台被采集机器上 |
| **Logstash** | Logstash 是动态数据收集管道，拥有可扩展的插件生态系统。      | JVM 编写，功能强大，支持复杂过滤转换，集中式部署          |

## 4.1 Beats 家族：不是只有 Filebeat

Beats 是一个采集器家族，每种 Beat 负责一种数据：

|Beat 类型|采集内容|运维场景|
|---|---|---|
|**Filebeat**|日志文件|本课程实验用的就是它，采集 Cisco 设备 syslog|
|Metricbeat|系统 / 服务指标|CPU、内存、Nginx 等指标（类似 Telegraf）|
|Packetbeat|网络流量数据包|抓包分析网络流量|
|Heartbeat|主动探测服务可用性|监控端口 / URL 是否通|
|Auditbeat|系统审计日志|文件变更、用户登录审计|

> 课程选 Filebeat 做日志采集，和前面选 Telegraf 做指标采集的思路完全一致 ——**轻量、无依赖、部署简单**。

## 4.2 Beats vs Logstash 选型对比

|对比维度|Beats（Filebeat）|Logstash|
|---|---|---|
|资源占用|极低（内存几十 MB）|高（JVM，起步几百 MB）|
|部署位置|边缘机器 / 每台服务器上|集中式部署在采集节点|
|处理能力|轻量过滤、简单转发|复杂解析、转换、富化|
|插件生态|基础插件|200+ 插件，对接各种数据源|
|典型架构|Filebeat → ES（简单场景）|Filebeat → Logstash → ES（复杂处理场景）|

> 实际生产架构通常是：**Filebeat 做边缘采集 → Logstash 做集中清洗 → ES 存储**。课程实验简化为 Filebeat → ES，因为只做基础日志采集。

## 4.3 采集层的三大数据处理能力

正文提到的 "解析、充实、匿名化" 是采集层的核心价值：

|能力|说明|网络运维场景|
|---|---|---|
|**解析（Parse）**|把非结构化日志拆成结构化字段|Cisco syslog 拆出时间、主机名、severity、消息内容|
|**充实（Enrich）**|给日志补充额外信息|给日志加上设备型号、位置、负责人等上下文|
|**匿名化（Anonymize）**|脱敏处理|抹掉日志中的 IP 地址、密码等敏感信息|

## 4.4 EFK 完整数据流

```
网络设备 syslog
    ↓
Filebeat（边缘采集，轻量转发）
    ↓
（可选：Logstash 做复杂清洗转换）
    ↓
Elasticsearch（存储 + 倒排索引）
    ↓
Kibana（搜索 + 可视化 + 大盘）
```

## 4.5 与 TIG 栈采集层的对应

|EFK 栈|TIG 栈|作用|
|---|---|---|
|Filebeat|Telegraf|采集端 Agent|
|Elasticsearch|InfluxDB|存储层|
|Kibana|Grafana|可视化层|

两套栈的架构思路一模一样，只是数据类型和优化方向不同。

# 5 生产级日志采集架构
## 5.1 一、原文提取

```
filebeat --- kafka --- vector --- elasticsearch --- kibana
```

这是**生产级日志采集架构**，比课程实验的简化版（Filebeat → ES → Kibana）多了两个中间缓冲 / 处理层。

## 5.2 二、各组件作用与为什么要加中间层

|顺序|组件|作用|为什么需要它|
|---|---|---|---|
|1|**Filebeat**|边缘采集 Agent，从网络设备 / 服务器采集 syslog 日志|和课程实验一样，轻量采集端|
|2|**Kafka**|消息队列，日志缓冲层|解耦 + 削峰：设备日志突发洪峰时，Kafka 先接住，下游 ES 按自己的速度消费，不会被冲垮|
|3|**Vector**|新一代数据采集 / 转换管道（Rust 编写，替代 Logstash）|集中做日志解析、清洗、字段提取、路由分流，比 Logstash 轻量、性能高|
|4|**Elasticsearch**|存储 + 全文搜索|同课程实验|
|5|**Kibana**|可视化 + 日志搜索|同课程实验|

## 5.3 三、为什么生产环境不能直接 Filebeat → ES

|问题|没有 Kafka/Vector 的后果|
|---|---|
|**日志突发洪峰**|设备同时刷大量日志，Filebeat 直接打满 ES，ES 崩溃，日志丢失|
|**ES 临时宕机**|Filebeat 直连 ES，ES 挂了日志就断了，恢复后无法补传|
|**需要复杂解析**|Filebeat 只做简单转发，复杂的 Cisco syslog 拆字段、富化、脱敏没法做|
|**多下游分发**|一份日志要同时发给 ES、Kafka、数据仓库，直连架构做不到灵活路由|

## 5.4 四、各中间层的核心价值
### 5.4.1 Kafka：削峰填谷 + 解耦

- **削峰**：网络设备故障时会瞬间刷大量告警日志，Kafka 作为缓冲队列，按 ES 的处理能力匀速消费
- **解耦**：Filebeat 只负责往 Kafka 写，不关心下游是谁；下游换 ES 或加新消费方，Filebeat 配置不用改
- **持久化**：ES 宕机期间日志存在 Kafka 里，ES 恢复后继续消费，不丢数据

### 5.4.2 Vector：替代 Logstash 的新一代管道

- **性能**：Rust 写的，内存占用只有 Logstash 的 1/10，吞吐量高几倍
- **功能**：支持 Grok 正则解析、字段重命名、条件路由、脱敏、格式转换
- **位置**：在 Kafka 和 ES 之间，消费 Kafka 里的原始日志，清洗后再写入 ES

## 5.5 五、课程实验 vs 生产架构对比

|层级|课程实验（简化版）|生产环境（完整版）|
|---|---|---|
|采集端|Filebeat|Filebeat|
|缓冲层|无|Kafka|
|清洗层|无|Vector（或 Logstash）|
|存储|Elasticsearch|Elasticsearch|
|展示|Kibana|Kibana|

> 学习路径：课程实验先把 Filebeat→ES→Kibana 跑通，理解基本原理；生产环境再引入 Kafka 做缓冲、Vector 做清洗，是规模上去之后的必然演进。

# 6 容器部署（监控ASAv）
## 6.1 拉起filebeat、elasticsearch、kibana容器

```
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# docker compose -f docker-compose-tls.yaml up -d
WARN[0000] /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_3_EFK_NetFlow/docker-compose-tls.yaml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion 
[+] up 5/5
 ✔ Network open_source_software_3_efk_netflow_qyt_net              Created                                                                                                                            0.0s
 ✔ Container open_source_software_3_efk_netflow-elasticsearch-1    Healthy                                                                                                                           27.1s
 ✔ Container open_source_software_3_efk_netflow-kibana-1           Healthy                                                                                                                           96.6s
 ✔ Container open_source_software_3_efk_netflow-filebeat-1         Started                                                                                                                           96.9s
 ✔ Container open_source_software_3_efk_netflow-filebeat-netflow-1 Started                                                                                                                            0.2s
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# 
```

```
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# docker ps
CONTAINER ID   IMAGE                                     COMMAND                  CREATED          STATUS                        PORTS                  NAMES
2e976b8c133b   elastic/filebeat:7.17.21                  "/usr/bin/tini -- /u…"   2 minutes ago    Up 37 seconds                 0.0.0.0:514->9001/udp, [::]:514->9001/udp                  open_source_software_3_efk_netflow-filebeat-1
ee8451fd9e92   docker.elastic.co/kibana/kibana:7.17.21   "/bin/tini -- /usr/l…"   2 minutes ago    Up About a minute (healthy)   0.0.0.0:5601->5601/tcp, [::]:5601->5601/tcp                  open_source_software_3_efk_netflow-kibana-1
c08fcebea4ab   elastic/elasticsearch:7.17.21             "/bin/tini -- /usr/l…"   2 minutes ago    Up 2 minutes (healthy)        0.0.0.0:9200->9200/tcp, [::]:9200->9200/tcp, 0.0.0.0:9300->9300/tcp, [::]:9300->9300/tcp   open_source_software_3_efk_netflow-elasticsearch-1
4cdc99d3acad   elastic/filebeat:7.17.21                  "/usr/bin/tini -- /u…"   12 minutes ago   Up 37 seconds                 0.0.0.0:2055->2055/udp, [::]:2055->2055/udp                  open_source_software_3_efk_netflow-filebeat-netflow-1
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# 
```

## 6.2 查看elasticsearch数据库

1、登录elasticsearch数据库
https://elasticsearch.qytopensource.com:9200/
elastic
Cisc0123

![[Pasted image 20261102002629.png]]

## 6.3 查看kibana展示

1、登录kibana数据库
https://kibana.qytopensource.com:5601/
elastic
Cisc0123

![[Pasted image 20261102002930.png]]

## 6.4 ASAv的日志配置

```
logging enable
logging trap debugging
logging host MGMT 192.168.31.208
```

## 6.5 kibana查看ASAv上报的日志

![[Pasted image 20261102102516.png]]

## 6.6 创建索引，过滤日志

![[Pasted image 20261102103002.png]]

![[Pasted image 20261102103717.png]]

![[Pasted image 20261102103818.png]]

# 7 EFK监控Nginx的web服务
## 7.1 新建1台Linux服务器，做下述操作
### 7.1.1 设置时区和时间

1、查看当前时间与时区
```
timedatectl status
```

2、设置中国时区（北京时间）
```
timedatectl set-timezone Asia/Shanghai
```

3、chronyd 时间同步（国内 NTP 源）
编辑配置：
```
vi /etc/chrony.conf
```
替换 pool，推荐国内源：
```
# pool 2.rocky.pool.ntp.org iburst
server ntp.aliyun.com iburst
```
重启并开机自启：
```
systemctl enable --now chronyd
systemctl restart chronyd
```
验证同步源：
```
chronyc sources -v
# 强制立刻步进对齐时间
chronyc makestep
```

4、只看本地时间
```
date
```

### 7.1.2 AI帮忙部署Nginx+Django部署web网页

[[Nginx-Django部署笔记]]

### 7.1.3 严重注意： 需要CentOS8 ， CentOS9或者Rockylinux9 不行会有如下的错误

```shell
runtime/cgo: pthread_create failed: Operation not permitted
SIGABRT: abort
```

### 7.1.4 安装filebeat

```
yum install -y wget

wget https://artifacts.elastic.co/downloads/beats/filebeat/filebeat-7.8.1-x86_64.rpm

rpm -ivh filebeat-7.8.1-x86_64.rpm
```

### 7.1.5 激活apache模块（Nginx）

```
cd /etc/filebeat/modules.d

mv nginx.yml.disabled nginx.yml

cat nginx.yml
```

### 7.1.6 修改配置文件

```
cd /etc/filebeat

# ls
fields.yml  filebeat.reference.yml  filebeat.yml  filebeat.yml-bak  modules.d

mv filebeat.yml filebeat.yml-bak
```

```shell
cat > /etc/filebeat/filebeat.yml << 'EOF'
# /etc/filebeat/modules.d下的nginx.yml,只需要去掉disabled即可
# 路径: /etc/filebeat
filebeat.config:
  modules:
    path: ${path.config}/modules.d/*.yml
    reload.enabled: false

processors:
  - add_cloud_metadata: ~
  - add_docker_metadata: ~

output.elasticsearch:
  hosts: ["https://elasticsearch.qytopensource.com:9200"]
  index: qytang-nginx-%{+yyyy.MM.dd}
  username: "elastic"
  password: "Cisc0123"
  ssl.certificate_authorities: ["/usr/share/filebeat/config/certs/ca.cer"]

setup.template.name: "qytang-nginx"
setup.template.pattern: "qytang-nginx-*"
setup.ilm.enabled: false
EOF
```

### 7.1.7 添加/etc/hosts，指向elasticsearch、kibana容器

```
cat >> /etc/hosts << 'EOF'
192.168.31.208 elasticsearch.qytopensource.com
EOF
```

### 7.1.8 创建ca.cer

```shell
mkdir -p /usr/share/filebeat/config/certs/
cat >/usr/share/filebeat/config/certs/ca.cer <<EOF
-----BEGIN CERTIFICATE-----
MIIFmDCCA4CgAwIBAgIUGIHWBkOg0CY6+IMPV7gjR3sVFhwwDQYJKoZIhvcNAQEN
BQAwUjELMAkGA1UEBhMCQ04xEDAOBgNVBAgTB2JlaWppbmcxEDAOBgNVBAcTB2Jl
aWppbmcxDzANBgNVBAoTBnF5dGFuZzEOMAwGA1UEAxMFcXl0Y2EwHhcNMjMwNTEz
MDM0MDAwWhcNNDMwNTA4MDM0MDAwWjBSMQswCQYDVQQGEwJDTjEQMA4GA1UECBMH
YmVpamluZzEQMA4GA1UEBxMHYmVpamluZzEPMA0GA1UEChMGcXl0YW5nMQ4wDAYD
VQQDEwVxeXRjYTCCAiIwDQYJKoZIhvcNAQEBBQADggIPADCCAgoCggIBAOZeyoLC
NByJi10DY/K7o9YOEue8plaF16hQ4YRzBUdPky/xeE1uDMNjtSP8iLVCo1aW6DfV
bsIhS6UNM/aeJtWtwLdDfSbvDIAH0k44sH2I6Vjg/Lh2sodcR+o9A7Ckcp/wBvGN
en5L5U8Bh0Q6xmCFbNoT3gioB/EFgM/Isbfr7NHx0eXMD5O8hENPLhn/LWp+Clu9
03luYmTfc5bJTABm8WBmWZU8IOxGZdgH76Y9jMfcm4wnTeARKD8S9ZxC8Slc0TWf
lW6OEToIhRpZ5zdlx+9V7UXLWwJRvVtpGodMos4hG3vUM5Dbi/axr87Q67+co9VQ
VxpZFFu2O3Uj+PyvOXz9ieEiO+7CmwJ1txbPWOwK6u+WiGpqWyKSJHRG939njNmS
OTrcJFJv/7hRuISe+OjuOc923ltur/dQ99BjWsisVIuPvXX26xLkynyPpShhmE7k
MDIIfcqIZHZFZ8T4MNYM/uvmx0EY8H5BuRJ58WdGvKkWJlC5T5oc3GUS1GXrwoi7
HtI9tp5r1IO8FbfKF6HiBz5ioiOdp8bS90vprwVXPWUNs79AIpTlkZi+fR7EYEMt
LMw8xfVmQd8m0c0EeGwhebFJxF45zAVGe2B+KH7MjBoENMIJNR+nY7cgDLCsMxJj
zhvt3MH1cFNbICy+J6JBAjhnXj0WUt16Lq+3AgMBAAGjZjBkMA4GA1UdDwEB/wQE
AwIBBjASBgNVHRMBAf8ECDAGAQH/AgECMB0GA1UdDgQWBBR7vyHTHkA7f/B2y9jf
u3r17XguGDAfBgNVHSMEGDAWgBR7vyHTHkA7f/B2y9jfu3r17XguGDANBgkqhkiG
9w0BAQ0FAAOCAgEAB33mMU0u0KSZhUt14b/wRKATouKKyF9OiS+91TFIpfJQMhO3
Vw0FFRNIUrwlw/j0S36ruONss+KOAF3IsGKp9KorxEvoX5xcuMFVDiljfNvjipRR
mdQMFDNUSZzinyKF9DOUTYbJLkyyuOAeQXxR90q2ltn59MFIeDjNXVnTV/ykpEKD
ZGv5vY+ricYvJCSzPUyvNFr59nX7RXcaCxJvFZxfvTbclW/DFZm6Sv+vo7lYCtOW
xLIMg2puQlYT4KVZwn6mEBYhKCkp24IqdiiMGUvrNOu299mwuoeEqO2VNoFoSnkF
0niYp8uSH/VFUvEilzJcUxbGa11sw4meBqt59oPCi+dycoUmySDBCWeGqumgZp52
VlL829JNMhx1Kp5bxSEwjZnXPTVovJ3RcQa7TovcFLCalbl28Dm6h/Vn25VIBEGa
zUW2XiGac7sGql+KKph+0bu5a8EDSJOEmWjPWcyCKzQj/8l14iqjgu0zQpJ+X+2k
Yb00hUi4gjpblbi/smoWo9UAQszw9Y+ZY6sPvR8qiIaCHUv10d4rmCxXqJai55cg
y94bXK5AmrQtxGPYasrJ8VbaD+PUW2srvG3ZssUMQAMPaBTLzh3kUVQ12li02oRV
8kg1crH49CMf61gKBT084IhYZPYP5ChfsWoONJWcSmH4J3dQtDbqKIgY/uo=
-----END CERTIFICATE-----
EOF
```

### 7.1.9 激活filebeat

```shell
systemctl enable filebeat
systemctl start filebeat
```

### 7.1.10 查看filebeat状态

```shell
systemctl status filebeat
```

```
[root@rocky-2 filebeat]# systemctl status filebeat
● filebeat.service - Filebeat sends log files to Logstash or directly to Elasticsearch.
     Loaded: loaded (/usr/lib/systemd/system/filebeat.service; enabled; preset: 5:185mdisabled)
     Active: active (running) since Mon 2026-11-02 00:30:43 EST; 1s ago
 Invocation: 398d56d2438d49619e3295f8c9e5ce44
       Docs: https://www.elastic.co/products/beats/filebeat
   Main PID: 2788 (filebeat)
      Tasks: 9 (limit: 10328)
     Memory: 19.9M (peak: 20.4M)
        CPU: 48ms
     CGroup: /system.slice/filebeat.service
             └─2788 /usr/share/filebeat/bin/filebeat -environment systemd -c /etc/filebeat/filebeat.yml -path.home /usr/share/filebeat -path.config /etc/filebeat -path.data /var/lib/filebeat -path.logs /var/log/filebeat

Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.700-0500        INFO        cfgfile/reload.go:164        Config reloader started
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.702-0500        INFO        log/input.go:152        Configured paths: [/var/log/nginx/access.log*]
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.702-0500        INFO        log/input.go:152        Configured paths: [/var/log/nginx/error.log*]
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.702-0500        INFO        eslegclient/connection.go:99        elasticsearch url: https://elasticsearch.qytopensource.com:9200
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.707-0500        INFO        [esclientleg]        eslegclient/connection.go:314        Attempting to connect to Elasticsearch version 7.17.21
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.843-0500        INFO        fileset/pipelines.go:134        Elasticsearch pipeline with ID 'filebeat-7.8.1-nginx-access-pipeline' loaded
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.866-0500        INFO        fileset/pipelines.go:134        Elasticsearch pipeline with ID 'filebeat-7.8.1-nginx-error-pipeline' loaded
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.866-0500        INFO        cfgfile/reload.go:224        Loading of config files completed.
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.866-0500        INFO        log/harvester.go:297        Harvester started for file: /var/log/nginx/error.log
Nov 02 00:30:43 rocky-2 filebeat[2788]: 2026-11-02T00:30:43.867-0500        INFO        log/harvester.go:297        Harvester started for file: /var/log/nginx/access.log
[root@rocky-2 filebeat]# 
```

### 7.1.11 浏览器访问Nginx

http://192.168.31.209/

## 7.2 浏览器登录kibana
### 7.2.1 kibana查看Nginx上报的日志

1、登录kibana
https://kibana.qytopensource.com:5601/
elastic
Cisc0123

![[Pasted image 20261102133355.png]]

### 7.2.2 创建索引，过滤日志

![[Pasted image 20261102133545.png]]

![[Pasted image 20261102133744.png]]

### 7.2.3 kibana可视化（饼状图）qytang-nginx-*

![[Pasted image 20261102134310.png]]

![[Pasted image 20261102134350.png]]

![[Pasted image 20261102134423.png]]

![[Pasted image 20261102134517.png]]

![[Pasted image 20261102134717.png]]

![[Pasted image 20261102134826.png]]

![[Pasted image 20261102134919.png]]

![[Pasted image 20261102135156.png]]

![[Pasted image 20261102180427.png]]

#### 7.2.3.1 问题解决
##### 7.2.3.1.1 根因（三个叠加问题）

|#|问题|证据|
|---|---|---|
|1|**Nginx 访问日志写在 `demo.access.log`，Filebeat 没采**|`/etc/nginx/conf.d/demo.conf` 指定 `access_log /var/log/nginx/demo.access.log`，而 Filebeat nginx module 默认只采 `/var/log/nginx/access.log*`；`access.log` 始终 0 字节，`demo.access.log` 有数据|
|2|**Filebeat 进程 failed，未运行**|systemd 显示 `failed (Result: exit-code)`，重启次数过多被熔断；panic 由 `add_cloud_metadata` / `add_docker_metadata` processor 在 Filebeat 7.8.1 老版本触发|
|3|**Nginx 进程时区残留 -0500**|系统时区已改为 Asia/Shanghai，但 Nginx worker 是旧时区下启动的，日志时间戳仍打 `-0500`；重启后恢复 `+0800`|

##### 7.2.3.1.2 已执行的修复

1. **209 `/etc/filebeat/modules.d/nginx.yml`**：access 的 `var.paths` 显式指向 `["/var/log/nginx/demo.access.log*"]`
2. **209 `/etc/filebeat/filebeat.yml`**：移除 `add_cloud_metadata` / `add_docker_metadata` 两个导致 panic 的 processor（已备份为 `.bak`）
3. **209**：`systemctl reset-failed filebeat && systemctl restart filebeat` —— Filebeat 现在 active，harvester 正常 tail `demo.access.log`
4. **209**：`systemctl restart nginx` —— 新日志时间戳已恢复 `+0800`
5. **本地 Windows PC**：curl 了 18 次 `http://192.168.31.209/` 不同路径，制造了 access 日志样本

##### 7.2.3.1.3 现在 ES 里的数据（可直接做饼图）

- `url.original` 分布：`/`(77)、`/headers/`(30)、`/api/now/`(23)、`/status/`(22)、`/about/`(21)、`/notexist/`(9)、`/login`(4)、`/favicon.ico`(2)、`/about`(1)
- `http.request.method`：GET 189 条
- 时间范围覆盖今天 05:19 ~ 18:19（北京时间），在 Last 24 hours 内

![[Pasted image 20261102182457.png]]

### 7.2.4 kibana可视化（表）qytang-asa-*

![[Pasted image 20261102140201.png]]

![[Pasted image 20261102140240.png]]

![[Pasted image 20261102140320.png]]

![[Pasted image 20261102140404.png]]

![[Pasted image 20261102140442.png]]
