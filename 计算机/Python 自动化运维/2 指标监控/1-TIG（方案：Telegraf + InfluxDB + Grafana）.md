---
笔记版本: "1.0"
创建时间: 2026-10-26
修订时间: 2026-11-01
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 InfluxDB
## 1.1 InfluxDB简介

1、产品定位
InfluxDB 是目前业界主流的时间序列数据库。
InfluxDB 是非关系型数据库，不用提前创建表。
InfluxDB 可以直接获取数据的最大值，最小值，无需python计算最大值、最小值。

2、什么是时间序列数据库？
数据格式中包含Timestamp（时间戳）字段，例如：某一时刻的环境温度，CPU 使用率等。

3、什么数据不包括 Timestamp？
几乎所有的数据都可以打上一个Timestamp字段。
时间序列数据的更重要的一个属性是如何去查询它，它包括数据的过滤，计算等。

4、postgreSQL数据库
是关系型数据库，适合复杂的表和表的关系。

## 1.2 InfluxDB三大特点

1、产品基础属性
InfluxDB 是一个开源的分布式时序、时间和指标数据库，使用 Go 语言编写，无需外部依赖。

2、三大核心特性
- **时序性（Time Series）**：与时间相关的函数的灵活使用（诸如最大、最小、求和等）
- **度量（Metrics）**：对实时大量数据进行计算
- **事件（Event）**：支持任意的事件数据，换句话说，任意事件的数据都可以做操作。

## 1.3 Telegraf InfluxDB

![[snmp-integration-influxdata-architecture.png|1412]]

| 层级    | 组件                                              | 核心能力                                                                          |
| ----- | ----------------------------------------------- | ----------------------------------------------------------------------------- |
| 数据源层  | Network Devices、Appliances、Containers、Endpoints | 各类被监控对象：网络设备、专用设备、容器、业务端点                                                     |
| 采集层   | **Telegraf**（官方采集代理）                            | 指标与事件采集上报代理，内置 SNMP、PING、Syslog、OpenConfig 等 200 + 插件                         |
| 采集层   | Community Data Sources（社区数据源）                   | 第三方采集工具：Cisco Pipeline、ntop、Nagios、Metamako                                   |
| 存储计算层 | **InfluxDB**                                    | 专用时序数据库，内置可视化、查询与任务引擎；支持指标、日志、链路、自定义 KPI；预制 K8s、应用、网络、系统等场景仪表盘；原生 Flux 查询脚本语言 |
| 消费应用层 | Grafana、Alerting Frameworks                     | 可视化仪表盘、告警框架                                                                   |
| 扩展能力层 | 服务发现、异常检测、机器学习、自定义函数                            | 基于拉模式的高级分析能力，支持公有云、Kubernetes 环境                                              |
https://www.influxdata.com/integration/snmp/

# 2 Telegraf
## 2.1 Telegraf简介

1、Telegraf简介
- Telegraf 是 InfluxData 公司推出的**开源、插件驱动的轻量级指标采集代理**，是 TIG（Telegraf + InfluxDB + Grafana）/ TICK 时序监控技术栈的采集层核心组件。
- 它基于 Go 语言开发，编译后为单二进制文件、无任何外部依赖，资源占用极低，核心作用是从各类系统、设备、服务中采集性能指标与事件数据，经过清洗、聚合后输出到时序数据库或其他目标系统，是运维监控、可观测性领域的主流采集工具

# 3 Grafana
## 3.1 Grafana简介

1、Grafana
- Grafana is a multi-platform open source analytics and interactive visualization web application. It provides charts, graphs, and alerts for the web when connected to supported data sources. It is expandable through a plug-in system. End users can create complex monitoring dashboards using interactive query builders.
- Grafana 是一款跨平台的开源数据分析与交互式可视化 Web 应用。对接受支持的数据源后，即可通过 Web 端提供图表、图形与告警能力。它通过插件体系实现功能扩展，最终用户可以通过交互式查询构建器，创建复杂的监控仪表盘。

https://grafana.com/

## 3.2 核心特征

| 特性         | 详细说明                                                                  |
| ---------- | --------------------------------------------------------------------- |
| 跨平台 Web 架构 | 纯 B/S 架构，浏览器即可访问，支持多操作系统部署，无需安装客户端                                    |
| 多数据源兼容     | 原生支持 InfluxDB、MySQL、Prometheus、Elasticsearch 等数十种主流数据源，同一仪表盘可混合对接多数据源 |
| 丰富可视化组件    | 内置折线图、柱状图、仪表盘、热力图、拓扑图、状态面板等数十种可视化组件，覆盖各类监控场景                          |
| 交互式查询分析    | 提供可视化查询构建器，无需编写代码即可配置指标查询、时间范围筛选、维度过滤，支持数据下钻分析                        |
| 原生告警引擎     | 内置告警规则能力，支持阈值告警、异常检测，对接邮件、钉钉、企业微信等多种通知渠道                              |

# 4 实践案例：Telegraf + InfluxDB + Grafana
## 4.1 配置Telegraf（配置文件telegraf.conf）
### 4.1.1 `[agent]` 全局配置

1、`[agent]` 全局配置
```
[agent]
  interval = "10s"           # 所有输入插件默认采集周期 10 秒
  round_interval = true       # 采集时间对齐到整 10s（:00, :10, :20...），避免相位漂移
  metric_batch_size = 1000   # 每次向输出端批量写入最多 1000 条 metric
  metric_buffer_limit = 10000# 输出端宕机时，最多在内存中缓存 10000 条；超出则丢弃旧数据
  collection_jitter = "0s"   # 采集抖动随机延迟（0s=不抖动，网络设备场景建议保持 0，防止与SNMP轮询错开）
  flush_interval = "10s"      # 向 InfluxDB 刷新写入的间隔，与采集周期对齐
  flush_jitter = "0s"        # 刷新抖动（0s）
  precision = "0s"            # 时间戳精度到秒（网络监控场景足够；若要毫秒级可设 "1ms"）
  hostname = ""              # 自动使用本机主机名作为 tag
  omit_hostname = false      # 不省略 hostname tag（每条 metric 都会带主机标识）
```

### 4.1.2 `[[outputs.influxdb_v2]]` 输出插件

1、`[[outputs.influxdb_v2]]` 输出插件
```
[[outputs.influxdb_v2]]
  urls = ["https://influx.qytopensource.com:8086"]
  token = "$INFLUX_TOKEN"          # 从环境变量读取
  organization = "$INFLUX_ORG"     # 从环境变量读取
  bucket = "$INFLUX_BUCKET"         # 从环境变量读取
  tls_ca = "/etc/telegraf/ca.pem"   # 自签名 CA 证书
```

| 配置项            | 含义                                                                               |
| -------------- | -------------------------------------------------------------------------------- |
| `urls`         | InfluxDB v2 API 地址，使用 **HTTPS**（8086 端口），域名 `influx.qytopensource.com` 表明是自建私有部署 |
| `token`        | InfluxDB v2 的 API Token（类似密码），通过环境变量注入，**不硬编码在配置文件中**—— 这是安全最佳实践                 |
| `organization` | InfluxDB v2 的组织名（v2 引入了 org/bucket 层级，区别于 v1 的 database/retention policy）        |
| `bucket`       | 数据写入的 Bucket（对应 v1 的 database）                                                   |
| `tls_ca`       | 指定 CA 证书文件路径，说明 InfluxDB 使用的是**自签名证书**而非公共 CA 签发，Telegraf 需要用本地 CA 来验证服务端身份      |

### 4.1.3 系统级输入插件（采集 Telegraf 本机指标）

1、系统级输入插件（采集 Telegraf 本机指标）
以下插件全部采集 **Telegraf 服务器自身** 的运行状态：

| 插件                     | 作用                                  | 关键参数                                                                                         |
| ---------------------- | ----------------------------------- | -------------------------------------------------------------------------------------------- |
| `[[inputs.cpu]]`       | CPU 使用率                             | `percpu = true`（每个核心单独上报）、`totalcpu = true`（同时汇总总使用率）、`report_active = false`（不报告 active 时间） |
| `[[inputs.disk]]`      | 磁盘分区使用量                             | `ignore_fs` 排除 tmpfs/devtmpfs/overlay 等临时文件系统，只采集真实磁盘                                        |
| `[[inputs.diskio]]`    | 磁盘 IO（读写吞吐、IOPS）                    | 无额外参数，使用默认                                                                                   |
| `[[inputs.kernel]]`    | 内核统计（context switch、中断、fork 数等）     | 默认                                                                                           |
| `[[inputs.mem]]`       | 内存使用量（available/used/free 等）        | 默认                                                                                           |
| `[[inputs.processes]]` | 进程总数（running/sleeping/zombie 等状态分布） | 默认                                                                                           |
| `[[inputs.swap]]`      | 交换分区使用                              | 默认                                                                                           |
| `[[inputs.system]]`    | 系统负载（load1/load5/load15）、运行时间       | 默认                                                                                           |
**这些是 Telegraf 的 "标准配置"**，确保监控服务器本身的健康状况也被纳入观测。

### 4.1.4 SNMP 输入插件（第一组）—— C8Kv 核心交换机

1、SNMP 输入插件（第一组）—— C8Kv 核心交换机
```
[[inputs.snmp]]
    agents = ["192.168.31.11:161", "192.168.31.12:161"]
    timeout = "5s"
    version = 2
    community = "qytangro"
    retries = 3
    max_repetitions = 30
    name = "C8Kv_Snmp_v2c"
```
**连接参数：**
- `agents`：两台 Cisco Catalyst 8000V 虚拟交换机（192.168.31.11 和 .12），走 UDP 161 端口
- `version = 2`：SNMPv2c（不是 v3），使用 community string 认证
- `community = "qytangro"`：**只读 community**（ro = read-only），命名风格符合传统网络习惯
- `timeout = "5s"` + `retries = 3`：SNMP 请求超时 5 秒，重试 3 次
- `max_repetitions = 30`：GETBULK 请求单次最大返回 30 个变量（影响表遍历效率）
- `name = "C8Kv_Snmp_v2c"`：该 measurement 在 InfluxDB 中的表名（SNMP 采集数据的 measurement 名）

#### 4.1.4.1 标量字段（System Scalar Fields）

```
    [[inputs.snmp.field]]
       name="sysuptime"
       oid="1.3.6.1.2.1.1.3.0"                    # 系统运行时间（HOST-RESOURCES-MIB::sysUpTime）

    [[inputs.snmp.field]]
       name="CPUTotal5sec"
       oid="1.3.6.1.4.1.9.9.109.1.1.1.1.3.7"     # Cisco CPU 5秒平均利用率（CISCO-PROCESS-MIB）

    [[inputs.snmp.field]]
       name="MemoryUsed"
       oid="1.3.6.1.4.1.9.9.109.1.1.1.1.12.7"    # CPU 内存已用

    [[inputs.snmp.field]]
       name="MemoryFree"
       oid="1.3.6.1.4.1.9.9.109.1.1.1.1.13.7"    # CPU 内存空闲

    # 以下是 IOSd 进程（路由引擎）的备用 OID（经典 CISCO-MIB）：
    [[inputs.snmp.field]]
       name="CPUTotal5sec-iosd"
       oid="1.3.6.1.4.1.9.2.1.56.0"              # OLD-CISCO-CPU-MIB 5秒CPU利用率

    [[inputs.snmp.field]]
       name="MemoryUsed-iosd"
       oid="1.3.6.1.4.1.9.9.48.1.1.1.5.1"        # CISCO-MEMORY-POOL-MIB 已用内存

    [[inputs.snmp.field]]
       name="MemoryFree-iosd"
       oid="1.3.6.1.4.1.9.9.48.1.1.1.6.1"        # CISCO-MEMORY-POOL-MIB 空闲内存
```
**设计意图：** 同时采集两套 CPU / 内存 OID——`CISCO-PROCESS-MIB`（1.3.6.1.4.1.9.9.109）和旧版 `OLD-CISCO-CPU-MIB` / `CISCO-MEMORY-POOL-MIB`（1.3.6.1.4.1.9.2 / 1.9.9.48）。这是因为不同 IOS-XE 版本对 MIB 的支持有差异，双路采集可以保证在各种设备版本上都能拿到数据。

#### 4.1.4.2 接口表（IF-MIB ifTable）

```
  [[inputs.snmp.table]]
    name = "interface_table"
    inherit_tags = ["hostname"]        # 继承 SNMP agent 的 hostname tag（即设备 IP/主机名）

    [[inputs.snmp.table.field]]
      name = "ifDescr"
      oid = "1.3.6.1.2.1.2.2.1.2"     # 接口名称（如 GigabitEthernet0/0）
      is_tag = true                    # 作为 tag 而非 field —— 因为接口名是分类维度

    [[inputs.snmp.table.field]]
      name = "ifInOctets"
      oid = "1.3.6.1.2.1.2.2.1.10"    # 入向字节数（64位？注意：这是32位计数器 ifInOctets）

    [[inputs.snmp.table.field]]
      name = "ifOutOctets"
      oid = "1.3.6.1.2.1.2.2.1.16"    # 出向字节数
```
**注意：** 这里用的是 **32 位计数器** `ifInOctets`（1.3.6.1.2.1.2.2.1.10），而非 64 位的 `ifHCInOctets`（1.3.6.1.2.1.31.1.1.1.6）。在千兆以上接口上，32 位计数器约 34 秒就会溢出（4.29Gbps × 1 秒 ≈ 4GB 溢出）。如果接口速率较高，建议改用 `ifHCInOctets` / `ifHCOutOctets`。
`ifDescr` 设为 `is_tag = true`：在 InfluxDB 中，tag 是索引维度，field 是数值。接口名作为 tag 可以按接口分组聚合。

### 4.1.5 SNMP 输入插件（第二组）—— ASA 防火墙

1、SNMP 输入插件（第二组）—— ASA 防火墙
```
[[inputs.snmp]]
    agents = ["10.10.1.211:161"]
    timeout = "5s"
    version = 2
    community = "qytangro"
    retries = 3
    max_repetitions = 30
    name = "ASA_Snmp_v2c"
```
**采集对象：** 一台 Cisco ASA 防火墙（10.10.1.211）。

#### 4.1.5.1 系统指标字段

```
    [[inputs.snmp.field]]
       name="CPUTotal1min"
       oid="1.3.6.1.4.1.9.9.109.1.1.1.1.7.1"    # CPU 1分钟平均利用率（注意后缀 .1 而非 .7）

    [[inputs.snmp.field]]
       name="MemoryUsed"
       oid="1.3.6.1.4.1.9.9.221.1.1.1.1.18.2.1" # ASA 专属内存 OID（CISCO-ENHANCED-MEMPOOL-MIB）

    [[inputs.snmp.field]]
       name="MemoryFree"
       oid="1.3.6.1.4.1.9.9.221.1.1.1.1.20.2.1" # ASA 内存空闲
```
**与交换机的区别：**
- ASA 不使用 `CISCO-PROCESS-MIB` 的 `.7` 后缀（那是 Route Processor 实例），而是用 `.1`
- ASA 内存使用 `CISCO-ENHANCED-MEMPOOL-MIB`（1.3.6.1.4.1.9.9.221），这是 ASA / 码型安全设备的专用 MIB

#### 4.1.5.2 接口表

结构与交换机的 `interface_table` 完全一致（`ifDescr`/`ifInOctets`/`ifOutOctets`），只是 measurement 名为 `asa_interface_table`。
```
    [[inputs.snmp.table]]
    name = "asa_interface_table"
    inherit_tags = ["hostname"]
    [[inputs.snmp.table.field]]
      name = "ifDescr"
      oid = "1.3.6.1.2.1.2.2.1.2"
      is_tag = true
    [[inputs.snmp.table.field]]
      name = "ifInOctets"
      oid = "1.3.6.1.2.1.2.2.1.10"
    [[inputs.snmp.table.field]]
      name = "ifOutOctets"
      oid = "1.3.6.1.2.1.2.2.1.16"
```

#### 4.1.5.3 VPN 隧道统计（ASA 特色）

```
    [[inputs.snmp.field]]
       name="TotalIPSec"
       oid="1.3.6.1.4.1.9.9.392.1.3.26.0"      # IPSec 隧道总数

    [[inputs.snmp.field]]
       name="L2LIPSec"
       oid="1.3.6.1.4.1.9.9.392.1.3.29.0"      # 站点到站点（Lan-to-Lan）IPSec 隧道数

    [[inputs.snmp.field]]
       name="AnyConnectVPN"
       oid="1.3.6.1.4.1.9.9.392.1.3.35.0"      # AnyConnect 远程接入 VPN 在线用户数

    [[inputs.snmp.field]]
       name="WebVPN"
       oid="1.3.6.1.4.1.9.9.392.1.3.38.0"      # WebVPN（Clientless SSL VPN）用户数
```
这些 OID 来自 **CISCO-IPSEC-MIB**（1.3.6.1.4.1.9.9.392），是 ASA 独有的 VPN 监控指标。Grafana 面板可以用这些数据画出 VPN 用户数趋势图。

## 4.2 配置InfluxDB（配置文件）
### 4.2.1 InfluxDB的说明

**InfluxDB v2 不需要提前 "建表"（CREATE TABLE）**。它采用 **schema-on-write**（写入时自动发现 schema）机制 —— 当 Telegraf 第一次把数据写进来时，measurement、tag key、field key 都会自动创建。

**Bucket = 数据库（要提前建），Measurement = 表（不用建，写数据时自动生成），Tag/Field = 列（自动发现）。** 这就是为什么你的 telegraf.conf 里只配置了 "采集什么、写到哪个 bucket"，完全没有 "建表语句"。

### 4.2.2 InfluxDB v2 容器化自动初始化

部署前的配置全部写在 `docker-compose.yml` 和 `scripts/create-user.sh` 里，首次启动容器时自动完成，不需要手动敲 `influx setup`。

#### 4.2.2.1 `docker-compose.yml` 中 InfluxDB 部分逐项解析

```yaml
  qyt-influx:
    image: influxdb:2.7.9
    ports:
      - "8086:8086"
    privileged: true  # 新添加的行
    volumes:
#      - ./data:/var/lib/influxdb2
#      - ./config:/etc/influxdb2
      - ./certs/influx-server.pem:/etc/ssl/influxdb/influxdb.crt
      - ./certs/influx-server-key.pem:/etc/ssl/influxdb/influxdb.key
      - ./scripts:/docker-entrypoint-initdb.d  # 确保 create-user.sh 在 ./scripts 目录中
    environment:
      - DOCKER_INFLUXDB_INIT_MODE=setup
      - DOCKER_INFLUXDB_INIT_USERNAME=admin
      - DOCKER_INFLUXDB_INIT_PASSWORD=Cisc0123
      - DOCKER_INFLUXDB_INIT_ORG=qytang
      - DOCKER_INFLUXDB_INIT_BUCKET=qytdb
      - INFLUXD_TLS_CERT=/etc/ssl/influxdb/influxdb.crt
      - INFLUXD_TLS_KEY=/etc/ssl/influxdb/influxdb.key
      - DOCKER_INFLUXDB_INIT_ADMIN_TOKEN=XxRe2v83jT9upMi_bK_mjgKGd7uZ3KSZ1Rh0y0KcB-kqmRVjYUCD_5fEMjYk7_aDPYb067TKW_LLB7JIAyXhYw==
    networks:
      qyt_net:
        aliases:
          - influx.qytopensource.com
    restart: always
```

##### 4.2.2.1.1 初始化相关环境变量（核心）

这些 `DOCKER_INFLUXDB_INIT_*` 变量是 InfluxDB v2 Docker 镜像**专门提供的自动初始化机制**，等价于你手动执行 `influx setup`：

|环境变量|值|作用|
|---|---|---|
|`DOCKER_INFLUXDB_INIT_MODE`|`setup`|告诉容器：首次启动时执行初始化（而不是直接启动服务）|
|`DOCKER_INFLUXDB_INIT_USERNAME`|`admin`|创建管理员用户|
|`DOCKER_INFLUXDB_INIT_PASSWORD`|`Cisc0123`|管理员密码|
|`DOCKER_INFLUXDB_INIT_ORG`|`qytang`|创建组织（对应你之前看到的 org ID `08beb3d9239c448b`）|
|`DOCKER_INFLUXDB_INIT_BUCKET`|`qytdb`|创建初始 bucket（永久保留，对应之前查到的 `06f9d8b76bd97641`）|
|`DOCKER_INFLUXDB_INIT_ADMIN_TOKEN`|`XxRe2v83jT9...`|**预设** admin token，而不是让系统随机生成|

> 关键：如果不设 `INIT_ADMIN_TOKEN`，首次启动后 token 会随机生成并打印在日志里，你得去翻日志才能拿到。这里**提前写死 token**，Telegraf 那边直接用同一个 token 连，不用后续配置 —— 这就是为什么 telegraf.conf 里写的是 `$INFLUX_TOKEN`，而 docker-compose.yml 里 Telegraf 服务的环境变量正好是这串 token。

##### 4.2.2.1.2 TLS 证书挂载

```
- ./certs/influx-server.pem:/etc/ssl/influxdb/influxdb.crt
- ./certs/influx-server-key.pem:/etc/ssl/influxdb/influxdb.key
```

|文件|作用|
|---|---|
|`influx-server.pem`|InfluxDB 服务端证书（公钥）|
|`influx-server-key.pem`|InfluxDB 服务端私钥|
|`ca.cer`|自签名 CA 根证书，挂载到 Telegraf 容器的 `/etc/telegraf/ca.pem`|

对应的环境变量：

```
INFLUXD_TLS_CERT=/etc/ssl/influxdb/influxdb.crt
INFLUXD_TLS_KEY=/etc/ssl/influxdb/influxdb.key
```

这两行告诉 InfluxDB 服务端：**用这个证书启动 HTTPS**，而不是默认的 HTTP。这就是为什么 telegraf.conf 里写的是 `https://influx.qytopensource.com:8086` 并且指定了 `tls_ca = "/etc/telegraf/ca.pem"`。

##### 4.2.2.1.3 网络别名（DNS 名称）

```
networks:
  qyt_net:
    aliases:
      - influx.qytopensource.com
```

这是 Docker 内部 DNS 别名。在 `qyt_net` 这个 bridge 网络里，其他容器（Telegraf、Grafana）可以用 `https://influx.qytopensource.com:8086` 访问 InfluxDB，而不用记 IP。证书里的 SAN 也包含了这个域名，所以 TLS 验证能通过。

> 注意：这个 DNS 别名**只在 Docker 网络内部有效**。你从宿主机浏览器访问 `https://influx.qytopensource.com:8086` 是不通的，需要在宿主机 `/etc/hosts` 里加 `127.0.0.1 influx.qytopensource.com`，或者用反向代理。

##### 4.2.2.1.4 被注释掉的 volumes（注意）

```
#      - ./data:/var/lib/influxdb2
#      - ./config:/etc/influxdb2
```

这两行被注释掉了，意味着：

- **数据没有持久化到宿主机的 `./data` 目录**
- 数据全部写在容器内部的 `/var/lib/influxdb2`
- **一旦容器被删除（docker rm），所有数据都会丢失！**

这是一个值得注意的隐患。`restart: always` 保证容器重启不丢数据，但 `docker-compose down && up` 重建容器就会丢。建议后续把这两行取消注释，做数据持久化。

#### 4.2.2.2 `create-user.sh` 脚本解析

这个脚本挂载到 `/docker-entrypoint-initdb.d/` 目录下。
InfluxDB 镜像的 entrypoint 机制是：
1. 先执行 `influx setup`（由 INIT_* 环境变量触发）
2. 然后扫描 `/docker-entrypoint-initdb.d/` 下所有 `.sh` 文件并按顺序执行

```shell
#!/bin/bash
set -e

# 定义用户名和密码变量
MY_USER="qytdbuser"
MY_PASSWORD="Cisc0123"

# 创建用户
influx user create --name ${MY_USER} --password ${MY_PASSWORD} --org ${DOCKER_INFLUXDB_INIT_ORG}

# 获取用户ID
BUCKET_ID=$(influx bucket list --org ${DOCKER_INFLUXDB_INIT_ORG} | grep ${DOCKER_INFLUXDB_INIT_BUCKET} | awk '{print $1}')

# 创建读写权限
influx auth create --user ${MY_USER} --write-bucket ${BUCKET_ID} --read-bucket ${BUCKET_ID}

# 写入到token.txt
influx auth list --user ${MY_USER} | grep ${MY_USER} | awk '{print $2}' > /docker-entrypoint-initdb.d/token.txt
```

##### 4.2.2.2.1 这个脚本的设计意图

| 步骤                      | 为什么要做                                                                    |
| ----------------------- | ------------------------------------------------------------------------ |
| 创建 `qytdbuser`          | 业务用户和 `admin` 管理员分离 ——Telegraf 只用业务 token，不用 admin token，权限最小化           |
| 只给 `qytdb` bucket 的读写权限 | `admin` token 有所有 bucket 的全权；`qytdbuser` 只能读写 `qytdb`，即使 token 泄露影响范围也有限 |
| 输出 token 到 `token.txt`  | 方便部署后查看这个业务用户的 token                                                     |

> **但实际当前环境里，Telegraf 用的是 admin token 而不是 qytdbuser 的 token**。看 docker-compose.yml 里 Telegraf 的环境变量：
```
 INFLUX_TOKEN=XxRe2v83jT9upMi...  ← 这是 INIT_ADMIN_TOKEN，不是 qytdbuser 的
 ```
> 这说明 `create-user.sh` 虽然执行了，创建了 `qytdbuser`，但 Telegraf 并没有用这个用户的 token。这是一个可以优化的点。

## 4.3 配置Grafana（配置文件grafana.ini）

**实际生效的自定义配置只有 4 个区块**，其余全部是注释掉的默认值。

### 4.3.1 实际生效的配置总览

| 区块                                             | 作用               | 核心变更                                               |
| ---------------------------------------------- | ---------------- | -------------------------------------------------- |
| `[server]`                                     | HTTPS 启用 + 自定义域名 | 从默认 HTTP 改为 HTTPS，绑定域名 `grafana.qytopensource.com` |
| `[auth.anonymous]`                             | 匿名访问组织映射         | 匿名用户默认归属 `Qytang` 组织，角色 `Viewer`                   |
| `[smtp]`                                       | 邮件告警通道           | 使用 QQ 邮箱 SMTP SSL 发送告警邮件                           |
| `[unified_alerting.state_history.annotations]` | 告警历史保留策略         | 使用默认值（永不过期、不限制数量）                                  |

### 4.3.2 `[server]` 区块详解（HTTPS 部署）

```
protocol = https
root_url = %(protocol)s://grafana.qytopensource.com:%(http_port)s/
cert_key = /etc/ssl/grafana/grafana.key
cert_file = /etc/ssl/grafana/grafana.crt
```

1、逐项解释

|配置项|含义|
|---|---|
|`protocol = https`|强制使用 HTTPS（默认是 `http`），配合下面的证书文件启用 TLS|
|`root_url`|浏览器访问 Grafana 的对外完整 URL。这里用了变量插值 `%(protocol)s` 和 `%(http_port)s`，实际渲染为 `https://grafana.qytopensource.com:3000/`。这个配置影响：① 邮件中的链接 ② 反向代理后的正确跳转 ③ WebSocket 连接地址|
|`cert_file`|TLS 证书文件路径（公钥）|
|`cert_key`|TLS 私钥文件路径（必须与证书配对）|

2、隐含的默认值（未注释但使用默认）
- `http_port = 3000`：Grafana 默认监听 3000 端口
- `http_addr =`：空值 = 绑定所有网卡（0.0.0.0）
- `domain = localhost`：已注释，但 `root_url` 已经覆盖了对外域名
- `enforce_domain = false`：不强制 Host Header 匹配

3、安全设计分析
- **与 InfluxDB 的 HTTPS 呼应**：telegraf.conf 中 InfluxDB 地址是 `https://influx.qytopensource.com:8086`，这里 Grafana 也用 `https://grafana.qytopensource.com`，整个 TIG 栈统一走 HTTPS，符合私有云 / 实验环境的安全规范。
- **证书路径** `/etc/ssl/grafana/`：说明证书是手动放置的（不是 Let's Encrypt 自动签发），大概率是自签名或内部 CA 签发的。
- **`root_url` 用了 `%(http_port)s`**：如果后续把 3000 端口改成 80/443，只需改 `http_port` 一处，`root_url` 自动跟随 —— 这是好的实践。

### 4.3.3 `[auth.anonymous]` 匿名访问区块

```
#enabled = true          ← 注意：这行是注释掉的！
org_name = Qytang
org_role = Viewer
#hide_version = false    ← 注释掉
```

1、关键发现：匿名访问实际是关闭的
很多人会误以为 `org_name = Qytang` 代表匿名访问已启用，但实际上 **`enabled = true` 那行被 `;` 注释掉了**。Grafana 的默认值是 `enabled = false`，所以：
- **匿名访问当前是关闭的**，用户必须登录才能看到仪表盘
- `org_name = Qytang` 和 `org_role = Viewer` 这两行虽然写了，但在 `enabled = false` 的情况下不生效
- 如果未来想开放公开仪表盘，只需取消 `;enabled = true` 的注释即可

2、如果启用匿名访问后的行为

|配置项|含义|
|---|---|
|`org_name = Qytang`|匿名用户自动加入名为 `Qytang` 的组织（不是默认的 Main Org）|
|`org_role = Viewer`|匿名用户权限为 Viewer（只能看，不能编辑）|
|`hide_version = false`|匿名用户能看到 Grafana 版本号|
> 这是网络监控场景的常见配置：如果你想让同事不用登录就能查看网络拓扑大盘，可以打开匿名访问 + Viewer 角色，既方便又安全。

### 4.3.4 `[smtp]` 邮件告警区块

```
enabled = true
host = smtp.qq.com:465
user = 993242016@qq.com
password = zgnloltjdbygbfbf
skip_verify = true
from_address = 993242016@qq.com
from_name = 993242016@qq.com
```

1、逐项解释

|配置项|含义|
|---|---|
|`enabled = true`|启用 SMTP 发信功能（Grafana Alerting 告警通知需要）|
|`host = smtp.qq.com:465`|QQ 邮箱 SMTP 服务器，**465 端口 = SSL 加密**（隐式 TLS，区别于 587 的 STARTTLS）|
|`user = 993242016@qq.com`|发信账号|
|`password = zgnloltjdbygbfbf`|**这不是 QQ 密码，是 SMTP 授权码**（QQ 邮箱在设置 → 账户 → POP3/SMTP 服务中生成的 16 位授权码）|
|`skip_verify = true`|跳过 SMTP 服务器 TLS 证书验证（因为 QQ 邮箱证书是公共 CA 签发的，这个设置其实多余，但不影响功能）|
|`from_address`|邮件发件人地址|
|`from_name`|邮件显示的发件人名称（这里直接用了邮箱地址，建议改成更友好的名称如 `TIG-Monitor`）|

2、隐含默认值
- `startTLS_policy = OpportunisticStartTLS`：默认值，但因为 465 端口是隐式 SSL，这个策略不适用
- `ehlo_identity`：默认用 Grafana 实例名

3、安全提醒（重要）
**SMTP 授权码直接明文写在配置文件中**。Grafana 的配置文件通常权限是 640（`grafana:grafana`），但 root 可读。建议：
1. 确认 `/etc/grafana/grafana.ini` 的文件权限是 `640` 且属主是 `grafana`
2. 不要把这个文件提交到 Git 仓库
3. 如果这个 QQ 邮箱授权码泄露，QQ 邮箱设置中可以一键作废

### 4.3.5 `[unified_alerting.state_history.annotations]`

```
max_age =
max_annotations_to_keep =
```

这两行**值为空**，意味着使用默认值：
- `max_age = 0`：告警注释永久保留
- `max_annotations_to_keep = 0`：不限制数量
在长期运行的监控系统中，这会导致 SQLite/MySQL 中的 annotation 表持续膨胀。如果数据量大，建议设置保留期，例如 `max_age = 30d`（保留 30 天）。

## 4.4 拉起业务容器

1、拉取Telegraf + InfluxDB + Grafana容器
```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/TIG(snmp_grpc)/TIG(InfluxDB_2)
docker compose up -d
```

## 4.5 登录InfluxDB
### 4.5.1 登录方式

1、登录网址
https://influx.qytopensource.com:8086/

2、账号密码
查看docker-compose.yml。
admin
Cisc0123

![[Pasted image 20261027171206.png]]

### 4.5.2 查看数据库数据

![[Pasted image 20261027173736.png]]

![[Pasted image 20261028161936.png]]

## 4.6 登录grafana
### 4.6.1 登录方式

1、登录网址
https://grafana.qytopensource.com:3000/

2、账号密码
admin
admin
修改密码：Cisc0123

![[Pasted image 20261027175210.png]]

## 4.7 配置grafana（web界面）
### 4.7.1 连接InfluxDB数据库
#### 4.7.1.1 增加InfluxDB数据库

![[Pasted image 20261027170553.png]]

![[Pasted image 20261027170658.png]]

#### 4.7.1.2 配置连接InfluxDB数据库的参数

1、根据docker-compose.yml、ca.cer信息，填写grafana参数
![[Pasted image 20261027180430.png]]

![[Pasted image 20261027180445.png]]

2、填写grafana参数
![[Pasted image 20261028102320.png]]

![[Pasted image 20261027180158.png]]

3、下述显示找到3个桶，则成功连接数据库
![[Pasted image 20261027180700.png]]

### 4.7.2 导入dashboard（仪表板）

![[Pasted image 20261027181220.png]]

![[Pasted image 20261027181411.png]]

![[Pasted image 20261027181532.png]]

![[Pasted image 20261027200429.png]]

### 4.7.3 设置邮件通知

![[Pasted image 20261027212430.png]]

![[Pasted image 20261027213635.png]]

![[Pasted image 20261027213713.png]]

![[Pasted image 20261027214048.png]]

![[Pasted image 20261027214146.png]]

![[Pasted image 20261027214235.png]]

### 4.7.4 设置钉钉机器人通知

1、配置钉钉机器人
获取 Webhook ，使用 Webhook 地址，向钉钉群推送消息。
https://oapi.dingtalk.com/robot/send?access_token=59df80195178996d5f2c8711c6c17e1071e4e19d5872a5a858d87a14b7dcf191

2、配置grafana的联络点
![[Pasted image 20261027220136.png]]

![[Pasted image 20261027220246.png]]

![[Pasted image 20261027220329.png]]

![[Pasted image 20261027221123.png]]

### 4.7.5 定义alert告警规则

![[Pasted image 20261027223425.png]]

```
from(bucket: "qytdb")
  |> range(start: v.timeRangeStart, stop:v.timeRangeStop) 
  |> filter(fn: (r) =>
    r._measurement == "C8Kv_Snmp_v2c" and 
    r._field == "CPUTotal5sec" 
  )
  |> keep(columns: ["_time", "_value", "agent_host"])
  |> yield(name: "CPU_utilization")
```
![[Pasted image 20261027224137.png]]

![[Pasted image 20261027224201.png]]

![[Pasted image 20261027224655.png]]

![[Pasted image 20261028101533.png]]

![[Pasted image 20261028101639.png]]

![[Pasted image 20261028101754.png]]

![[Pasted image 20261028101844.png]]

![[Pasted image 20261027225627.png]]

### 4.7.6 测试效果

1、路由器触发告警
```
C8Kv1#show tech-support 
```

2、grafana发送邮件或者钉钉机器人
![[Pasted image 20261027231312.png]]

## 4.8 down掉容器

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/TIG\(snmp_grpc\)/TIG\(InfluxDB_2\)/
docker compose down
```
