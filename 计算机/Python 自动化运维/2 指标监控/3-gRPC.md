---
笔记版本: "1.0"
创建时间: 2026-10-30
修订时间: 2026-10-30
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 gRPC

1、gRPC

|英文原文|中文翻译 / 释义|
|---|---|
|Cisco IOS® XE is the network operating system for the enterprise.|Cisco IOS XE 是面向企业级场景的网络操作系统。|
|It runs on switches such as the Cisco® Catalyst® 9000 family; routers such as the Cisco ASR 1000 Series, Cloud Services Router (CSR) 1000v, and 1000 and 4000 Series Integrated Services Routers (ISRs); and the Cisco Catalyst 9800 Series Wireless Controllers, as well as a few other hardware and virtual platforms both on-premises and in the public cloud.|它运行在以下设备上：Catalyst 9000 系列交换机、ASR 1000 系列路由器、CSR 1000v 云服务路由器、ISR 1000/4000 系列集成多业务路由器、Catalyst 9800 系列无线控制器，以及其他本地部署和公有云环境中的硬件 / 虚拟平台。|
|Since Cisco IOS XE Release 16.6, there has been support for Model-Driven Telemetry (MDT)[模型驱动 (YANG) 的遥感技术], which provides network operators with additional options for getting information from their network using the NETCONF interface.|自 IOS XE 16.6 版本起，开始支持模型驱动遥测（MDT），网络运维人员可通过 NETCONF 接口从网络中获取数据。|
|The introduction of Google Remote Procedure Call (gRPC) based MDT to Release 16.10 now provides an additional interface for telemetry publication, backed by YANG data models.|自 16.10 版本起，引入了基于 Google RPC（gRPC）的 MDT，提供了另一套遥测发布接口，底层同样基于 YANG 数据模型。|
|Unlike the original NETCONF telemetry interface, which is "dial in" [NETCONF 是 dial in] and session based, the gRPC interface is "dial out" [GRPC 是 dial out] and is based on configuration within the Cisco IOS XE device.|与原始的 NETCONF 遥测接口（dial in 接入模式、基于会话）不同，gRPC 接口是 dial out 外发模式，基于设备本地配置生效。|

2、三接口对比表（核心）

|对比项|NETCONF|gRPC|gNMI|
|---|---|---|---|
|**IOS XE 起始版本**|16.6+|16.10+|16.12+|
|**工作模式**|Dial-in, pull（接入模式，采集端主动拉取）|Dial-out, push（外发模式，设备主动推送）|Dial-in, pull（接入模式，采集端主动拉取）|
|**配置方式**|Per session（按会话临时配置，不持久化）|Configuration based（基于设备配置，持久化保存）|Per session（按会话临时配置）|
|**遥测接收端角色**|Client（客户端，采集端是 Client）|Server（服务端，采集端是 Server）|Client（客户端）|
|**编码格式**|XML|JSON + Protobuf|JSON_IETF|
|**安全机制**|SSH + PKI（基于 SSH 加密通道 + 公钥基础设施）|Plain text（明文传输，不加密）|TLS Certificate（基于 TLS 证书加密）|
|**数据模型**|YANG|YANG|YANG|

3、底部参考链接
Cisco 官方白皮书链接
https://www.cisco.com/c/en/us/products/collateral/wireless/catalyst-9800-series-wireless-controllers/white-paper-c11-743401.pdf

4、实验提示框
注意：一定要配置好 C8Kv 的时区与时间
本次实验 C8Kv 版本 17.08.01a

## 1.1 三大遥测接口的版本演进时间线

这是 Cisco MDT 能力的版本发展脉络，也是实验环境选型的依据：

|版本节点|新增能力|意义|
|---|---|---|
|16.6|NETCONF 遥测（最早的 MDT）|第一次有了模型化遥测，但只能 dial-in，基于会话|
|16.10|gRPC 遥测（Dial-out）|支持设备主动推送，配置持久化，大规模部署成为可能|
|16.12|gNMI 遥测|对齐 OpenConfig 标准，支持 TLS 加密，多厂商统一|

> 本次实验用的 **C8Kv 版本 17.08.01a**，三个接口全部支持，实验环境很新。

## 1.2 安全机制对比（生产环境必看）

这是表格里最容易被忽略但最重要的一行：

|接口|加密方式|生产建议|
|---|---|---|
|NETCONF|SSH 加密|安全，但 dial-in 模式不适合大规模|
|**gRPC**|**明文（Plain text）**|⚠️ 注意：原生 gRPC 遥测默认不加密，仅适合内网可信环境，实验环境用没问题，生产环境要叠加 IPsec / 加密通道|
|gNMI|TLS 证书加密|最安全，推荐生产大规模部署使用|

> 实验提示「一定要配置好时区与时间」的原因：TLS 证书校验依赖设备时间准确，如果时间不对，证书有效期校验会失败，gNMI/gRPC 连接会被拒绝。

## 1.3 采集端角色定位（反向理解）

这是表格里容易搞反的点：

- **NETCONF/gNMI 模式下**：采集端是 **Client**，设备是 Server—— 采集端主动连上来
- **gRPC 模式下**：采集端是 **Server**，设备是 Client—— 设备主动连过来推数据

> 对应 Telegraf 配置：用 gRPC 接收遥测时，Telegraf 要配置成监听端口的 gRPC Server；用 gNMI 拉遥测时，Telegraf 是主动连设备的 gNMI Client。

## 1.4 实验注意事项

1. **时区时间必须配置准确**：不仅是 TLS 证书校验需要，遥测数据的时间戳也依赖设备本地时间，时间错了 InfluxDB 里存的数据时间线就全乱了，Grafana 图表会对不上。
2. **版本确认**：C8Kv 17.08.01a 是较新版本，gRPC 和 gNMI 功能都完整支持，实验命令不会因为版本差异报错。
3. **编码格式差异**：gRPC 用 JSON+Protobuf，NETCONF 用 XML——Telegraf 插件要对应选择，不能配错。

## 1.5 一句话总结

> **NETCONF 是最早的 MDT（16.6，dial-in，XML/SSH）；gRPC 是 Cisco 主推的大规模推送方案（16.10，dial-out，Protobuf / 明文）；gNMI 是标准组织的下一代方案（16.12，dial-in，TLS 加密）。课程实验主要用 gRPC dial-out 模式。**

# 2 gRPC vs SNMP

| 英文原文                                                                                                                                                                                                                                                        | 中文翻译 / 释义                                                                                                                     |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Traditionally, Simple Network Management Protocol (SNMP) has been highly successful for monitoring enterprise networks.                                                                                                                                     | 传统上，简单网络管理协议（SNMP）在企业网络监控领域一直被广泛使用。                                                                                           |
| but it has limitations: unreliable transport, inconsistent encoding between versions, and limited filtering and data retrieval options.                                                                                                                     | 但 SNMP 存在明显缺陷：<br>· **传输层不可靠**（基于 UDP，无重传、无连接）<br>· **各版本编码不一致**（v1/v2c/v3 格式差异大）<br>· **数据过滤和获取能力有限**（只能逐 OID 轮询，无法按结构化模型订阅） |
| as well as the impact to the CPU and memory of the running device when multiple network monitoring solutions poll the device simultaneously.                                                                                                                | 当多个监控系统同时轮询同一台设备时，会对设备的 CPU 和内存造成严重冲击。                                                                                        |
| Model-driven telemetry with gRPC addresses many of the shortfalls of the legacy monitoring capabilities and provides an additional interface that telemetry is now available to be published from.                                                          | 基于 gRPC 的模型驱动遥测，解决了传统监控方案的诸多短板，提供了一套全新的遥测数据发布接口。                                                                              |
| Yes, this is a push-based feature. No longer do you need to poll the device and ask for operational data or the current configuration state.                                                                                                                | 它是**推送（Push）模式**：不再需要采集端反复轮询设备、主动索要运行数据或配置状态。                                                                                 |
| Now you just decide what data is needed, how often, and where to send it to.                                                                                                                                                                                | 你只需要定义三件事：**采集什么数据、多久采集一次、把数据发到哪里**。                                                                                          |
| Once the configuration is in place, the Cisco IOS XE device happily publishes the telemetry data to the third-party collectors, your monitoring tools, big data search and visualization engines such as Splunk and Elastic, or even to a simple text file. | 配置完成后，Cisco IOS XE 设备会自动将遥测数据发布到各类接收端：第三方采集器、你的监控系统、Splunk/Elastic 这类大数据分析平台，甚至直接写到文本文件。                                      |
| what you do with the data is totally configurable.                                                                                                                                                                                                          | 数据拿到之后怎么用，完全由你自定义。                                                                                                            |
| In the example described here we use Telegraf plus InfluxDB plus Grafana to receive, store, and visualize the data.                                                                                                                                         | 本课程示例使用 **Telegraf + InfluxDB + Grafana** 三件套，分别完成数据接收、存储和可视化。                                                                |

|框|对应组件|职能|
|---|---|---|
|接受|Telegraf|接收 gRPC 推送的遥测数据|
|存储|InfluxDB|时序数据库存储指标|
|可视化|Grafana|图表展示与告警|

## 2.1 SNMP 四大固有缺陷（gRPC 遥测要解决的痛点）

| 缺陷               | 技术根因                   | 运维后果                       |
| ---------------- | ---------------------- | -------------------------- |
| **传输不可靠**        | 基于 UDP 无连接传输           | 丢包后无法感知，监控数据缺失             |
| **版本间编码不一致**     | v1/v2c/v3 各自独立，MIB 碎片化 | 多厂商设备解析逻辑复杂，开发成本高          |
| **数据过滤能力弱**      | 只能按 OID 逐节点查询          | 每次轮询大量冗余数据，带宽浪费            |
| **多采集端冲击设备 CPU** | 轮询模式下每个监控系统都独立发请求      | 设备同时被 N 个系统轮询，CPU 飙升影响业务转发 |

## 2.2 gRPC 遥测 vs SNMP 核心对比

|对比维度|SNMP|gRPC MDT|
|---|---|---|
|通信模型|Pull（采集端轮询）|Push（设备主动推送）|
|传输协议|UDP|HTTP/2 over TCP|
|数据格式|明文 OID 数字|Protobuf/JSON 结构化|
|数据模型|私有 MIB|标准 YANG|
|实时性|分钟级|亚秒～秒级近实时|
|设备资源消耗|高（频繁被轮询）|低（只发订阅的数据）|
|带宽效率|低（大量无效轮询）|高（只发变化 / 周期数据）|
|扩展性|差（新增指标要改 MIB）|好（YANG 模型标准化）|

## 2.3 gRPC 遥测的 "三要素" 配置模型

课程反复强调，配置遥测只需要定义三件事：

1. **采什么**（What）：通过 YANG XPath 指定订阅的数据路径（接口流量、CPU、BGP 邻居等）
2. **多久采一次**（How often）：周期上报（如 10 秒一次）或 on-change 变更触发
3. **发到哪里**（Where）：采集端的 IP、端口（Telegraf 的 gRPC 监听地址）

> 对比 SNMP：SNMP 是采集端自己决定 "我要去哪个设备、查哪个 OID、多久查一次"；gRPC 是设备自己按配置主动往外送数据。

## 2.4 数据生态对接能力

gRPC 推送的是标准结构化数据，接收端不局限于 Telegraf：

- 可对接 **Splunk、Elastic（ELK）** 做日志 / 指标联合分析
- 可对接 Kafka 做大规模数据管道
- 可直接写文件做离线分析
- 这就是 "模型驱动" 的价值 —— 数据格式标准化后，任何能解析 Protobuf 的系统都能接收

## 2.5 本课程 TIG 链路定位

这一页把整个监控闭环的分工讲清楚了：

```
Cisco 设备（gRPC push 数据）
    ↓
Telegraf（接收/解析/清洗）
    ↓
InfluxDB（时序存储）
    ↓
Grafana（可视化/告警）
```

后续实验就是按照这个链路，从设备侧 gRPC 配置开始，一路打通到 Grafana 出图。

# 3 Model-Driven Programmability on Cisco Devices（Cisco 设备的模型驱动可编程架构）

1、架构图三层结构

|层级|左列（NETCONF 栈）|中列（RESTCONF 栈）|右列（gRPC 栈）|
|---|---|---|---|
|**最上层：客户端**|NETCONF Clients（NETCONF 客户端，如 Ansible、Nornir、采集端）|RESTCONF Clients（RESTCONF 客户端，如浏览器、Python requests）|gRPC Clients（gRPC 客户端，接收遥测数据的采集端）|
|**中间层：传输 / 框架**|SSH（安全外壳协议，默认端口 830）|Web Server（内置 Web 服务器，HTTP/HTTPS）|gRPC Framework（gRPC 通信框架）|
|**下层：设备代理**|NETCONF Agent（设备端 NETCONF 守护进程）|RESTCONF Agent（设备端 RESTCONF 守护进程）|gRPC Agent（设备端 gRPC 遥测守护进程）|
|**底部共享层**|← 统一指向 YANG Models（YANG 数据模型）→|||
|**最底层**|Data Store（设备内置数据存储，即运行配置 / 状态数据库）|||

![[Pasted image 20261030180512.png]]

## 3.1 三大管理接口的统一架构逻辑

这张图讲清楚了 Cisco 模型化接口的本质：**上层协议不同，但底层共享同一套 YANG 模型和 Data Store**。

|接口|传输协议|端口|数据格式|主要用途|
|---|---|---|---|---|
|**NETCONF**|SSH|830|XML|配置下发、批量管理（Ansible/Nornir 用的就是它）|
|**RESTCONF**|HTTP/HTTPS|443/80|JSON|RESTful API 风格管理，适合 Web 集成|
|**gRPC**|HTTP/2|57500（默认）|Protobuf|遥测数据推送（MDT Dial-out）|

> 关键结论：三种接口只是 "不同的门"，进去之后都是同一套 YANG 模型、同一个 Data Store。所以你用 NETCONF 配的接口，用 RESTCONF 能查到，用 gRPC 能推送出来 —— 数据是统一的。

## 3.2 gRPC 为什么 "类似于 SNMP Trap"

右侧绿色框的标注是理解 gRPC 遥测的关键类比：

|对比|SNMP Trap|gRPC Dial-out 遥测|
|---|---|---|
|方向|设备主动向管理站发告警|设备主动向采集端推数据|
|触发|事件发生时主动上报|按周期 / 变更时主动推送|
|接收端|Trap 接收器（监听端口）|gRPC Server（Telegraf 监听端口）|
|区别|Trap 是事件告警，数据量小、无连接|gRPC 是持续流数据，结构化、标准化|

> 本质上：gRPC 遥测就是**升级版的、结构化的、持续流式的 SNMP Trap**—— 它不再只在故障时发一条告警，而是持续把指标数据推给采集端。

## 3.3 YANG Models 作为统一 "数据字典"

这是整个架构的核心设计：

- 所有配置项、状态项都用 YANG 模型定义成标准化的数据路径（XPath）
- NETCONF/RESTCONF/gRPC 三种接口都基于这套模型做操作
- 好处：你学会一个 YANG 模型的路径，换什么接口都能用，不用重新学

## 3.4 Data Store 的概念

最底部的 Data Store 是设备内部的统一数据库：

- 包含设备的运行配置、接口状态、路由表、邻居表等所有可管理的数据
- 所有 Agent（NETCONF/RESTCONF/gRPC）都从这里读写数据
- 这就是为什么模型化接口能做到 "配置和状态统一"—— 不像传统 CLI 那样配置和执行是分离的

## 3.5 与课程技术栈的对应关系

|课程工具|对应架构图中的哪一层|
|---|---|
|Ansible / Nornir|NETCONF Clients（配置管理客户端）|
|Telegraf（gRPC 接收）|gRPC Clients（遥测接收端）|
|InfluxDB / Grafana|采集端下游的存储与展示系统|

## 3.6 一句话总结

> Cisco 设备提供了 "三套门、一套数据" 的模型化可编程架构：NETCONF 走 SSH 做配置管理，RESTCONF 走 HTTP 做 Web API，gRPC 走 HTTP/2 做遥测推送；三者底层共享 YANG 模型和 Data Store，是现代网络自动化和监控的统一基础。

# 4 整体示意图

![[Pasted image 20261030195904.png]]

|位置|组件|连接协议|作用说明|
|---|---|---|---|
|左上|**YANGSuite**|NETCONF（蓝色箭头向下）|YANG 模型工具，通过 NETCONF 连接设备，用于查看 / 调试设备支持的 YANG 数据路径|
|左中|**C8Kv1**|gRPC（绿色箭头向下）|Cisco Catalyst 8000v 虚拟路由器（IOS XE 17.08 版本），作为遥测数据源，通过 gRPC Dial-out 主动推送数据|
|左下|**telegraf**|http://qyt-influx:8086（红色标签向右）|Telegraf 采集代理，接收设备 gRPC 推送的遥测数据，解析后写入 InfluxDB|
|中间|**InfluxDB**|http://qyt-influx:8086（红色双向箭头）|时序数据库，存储网络指标数据，监听 8086 端口提供 HTTP API|
|右上|**WIN11**|HTTP（黑色箭头向下）|Windows 11 客户端，浏览器访问 Grafana 可视化界面|
|右下|**Grafana**|HTTP|可视化大盘，从 InfluxDB 查询数据渲染图表|

|标签|含义|
|---|---|
|`http://qyt-influx:8086`|InfluxDB 的 HTTP API 地址，主机名 `qyt-influx`，端口 8086|
|NETCONF|Cisco 设备默认 NETCONF 端口 830，基于 SSH|
|gRPC|Cisco MDT 遥测推送端口，默认 57500|
|HTTP|Grafana Web 界面端口 3000（图中未标注，实际实验用）|

## 4.1 实验完整数据链路（端到端）

这张图是整个 2.1 指标监控章节的实验总览，数据流向如下：

```
① YANGSuite ──NETCONF──→ C8Kv1（设备配置/调试YANG路径）
                                │
                                │ gRPC Dial-out（设备主动推送遥测数据）
                                ▼
② telegraf ←──接收遥测数据── C8Kv1
        │
        │ HTTP:8086（写入时序数据）
        ▼
③ InfluxDB（存储指标）
        ▲
        │ HTTP:8086（查询数据）
        │
④ Grafana ←──查询渲染── InfluxDB
        ▲
        │ HTTP:3000（浏览器访问）
        │
⑤ WIN11 用户浏览器
```

## 4.2 各组件在实验中的角色分工

|组件|角色|本实验中的具体作用|
|---|---|---|
|**YANGSuite**|调试工具|连接 C8Kv1，浏览设备支持的 YANG 模型路径，确认要订阅哪些遥测数据节点|
|**C8Kv1**|数据源|Cisco 8000v 虚拟路由器，配置 gRPC 遥测订阅，把接口流量、CPU 等指标推给 Telegraf|
|**Telegraf**|采集器|作为 gRPC Server 监听 57500 端口，接收设备推送的 kvGPB 格式数据，解析后写入 InfluxDB|
|**InfluxDB**|存储|时序数据库，按时间戳存储所有网络指标，支持 SQL/Flux 查询|
|**Grafana**|可视化|连接 InfluxDB 数据源，绘制接口流量图、CPU 利用率等监控大盘|
|**WIN11**|操作端|用户用浏览器访问 Grafana，查看监控图表|

## 4.3 两条不同方向的连接，别搞混

这张图最容易混淆的是两种协议的方向：

- **NETCONF（YANGSuite → C8Kv1）**：采集端 / 调试工具**主动连入**设备（Dial-in），用于配置和查询 YANG 路径
- **gRPC（C8Kv1 → Telegraf）**：设备**主动推出**数据到采集端（Dial-out），用于遥测数据流式推送

> 对应前面讲的 Dial-in vs Dial-out：YANGSuite 用的是 Dial-in（主动连设备），Telegraf 接收 gRPC 用的是 Dial-out（设备主动推过来）。

## 4.4 主机名 `qyt-influx` 的含义

- `qyt` = 乾颐堂（课程机构拼音首字母）
- `influx` = InfluxDB 服务器
- 这个主机名应该是实验环境中预先配置好的 DNS 或 hosts 映射，指向 InfluxDB 所在的 Linux 服务器

## 4.5 实验学习路径预告

按照这个拓扑，后续实验步骤应该是：

1. 配置 C8Kv1 的 NETCONF，用 YANGSuite 连接验证
2. 在 C8Kv1 上配置 gRPC 遥测订阅，指向 Telegraf 的 IP: 端口
3. 配置 Telegraf 的 gRPC 输入插件和 InfluxDB 输出插件
4. 在 Grafana 中添加 InfluxDB 数据源，建监控大盘
5. 验证数据从设备 → Telegraf → InfluxDB → Grafana 全链路打通

# 5 设备配置分析

1、路由器侧 gRPC 遥测配置（Cisco IOS XE）
```
~~~ 注意一定要设置时区和时间 ~~~

netconf-yang

telemetry ietf subscription 666
 encoding encode-kvgpb
 filter xpath /process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds
 stream yang-push
 update-policy periodic 1000
 receiver ip address 192.168.31.208 57000 protocol grpc-tcp
```

| 配置行                                                                            | 逐行解释                                                                                 |
| ------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `netconf-yang`                                                                 | 全局开启 NETCONF-YANG 服务，是 MDT 遥测的前置依赖                                                   |
| `telemetry ietf subscription 666`                                              | 创建一个编号为 666 的 IETF 标准遥测订阅（订阅 ID 自定义，本地有效）                                            |
| `encoding encode-kvgpb`                                                        | 编码格式使用 kvGPB（键值对版 Protobuf），对应前面讲的 Cisco 专用编码                                        |
| `filter xpath /process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds` | 订阅的数据路径（XPath）：采集设备 **5 秒窗口的 CPU 利用率**。`process-cpu-ios-xe-oper` 是 Cisco 原生 YANG 模块名 |
| `stream yang-push`                                                             | 流类型为 YANG Push（标准模型推送）                                                               |
| `update-policy periodic 1000`                                                  | 更新策略：周期上报。**单位是 100 微秒（ms 的百分之一），1000 = 10 秒上报一次**                                   |
| `receiver ip address 10.10.1.205 57000 protocol grpc-tcp`                      | 接收端地址：`10.10.1.205`（Telegraf 所在 Docker 宿主机 IP），端口 `57000`，协议为 gRPC over TCP          |

2、Telegraf 配置文件（telegraf.conf）
```
[[inputs.cisco_telemetry_mdt]]
  # ## Telemetry transport can be "tcp" or "grpc".
  # ## using the grpc transport.
  transport = "grpc"
  # ## Address and port to host telemetry listener
  service_address = ":57000"
```

|配置项|解释|
|---|---|
|`[[inputs.cisco_telemetry_mdt]]`|Telegraf 的 Cisco MDT 遥测输入插件|
|`transport = "grpc"`|传输协议使用 gRPC（对应设备侧 `grpc-tcp`）|
|`service_address = ":57000"`|Telegraf 监听 57000 端口，等待设备推送数据|
|标注「telegraf 开放端口」|这个端口必须在 Docker 中映射出来，设备才能访问到|

3、Docker Compose 配置（docker-compose.yml）
```
qyt-telegraf:
  image: "telegraf"
  user: root
  volumes:
    - ./telegraf.conf:/etc/telegraf/telegraf.conf:ro
  networks:
    - qyt_net
  ports:
    - "57000:57000"
  depends_on:
    - "qyt-influx"
  restart: always
```

| 配置项                               | 解释                                                          |
| --------------------------------- | ----------------------------------------------------------- |
| `image: "telegraf"`               | 使用官方 Telegraf 镜像                                            |
| `user: root`                      | 容器内以 root 运行                                                |
| `volumes: ./telegraf.conf:...:ro` | 把宿主机当前目录的 telegraf.conf 挂载进容器，只读                            |
| `networks: qyt_net`               | 加入自定义 Docker 网络，与 InfluxDB/Grafana 容器互通                     |
| `ports: "57000:57000"`            | **Docker 端口映射**：宿主机 57000 → 容器 57000，这样设备才能把数据推送到宿主机的 57000 |
| `depends_on: qyt-influx`          | 启动顺序依赖 InfluxDB 容器先启动                                       |
| `restart: always`                 | 容器开机自动重启                                                    |

## 5.1 设备侧 MDT 配置的六要素

这是 Cisco IOS XE 配置 gRPC 遥测的标准模板，必须理解每一行作用：

1. **开启 netconf-yang**：前置条件，不开则 MDT 不工作
2. **创建订阅 ID**：本地编号，唯一即可
3. **指定编码**：kvGPB（Cisco 推荐）
4. **指定 XPath 过滤器**：订阅哪些数据，必须是合法的 YANG 路径
5. **指定推送周期**：单位是 100ms（百分之一秒），注意换算
6. **指定接收端**：IP + 端口 + 协议

## 5.2 端口映射的三层一致性

这是实验最容易踩坑的地方，三个端口必须对应：

```
设备配置 receiver 端口 57000
        ↓ 访问
Docker 宿主机 57000（ports 映射的左侧）
        ↓ 转发到容器
Telegraf 容器内监听 57000（service_address）
```

如果 Docker 映射端口写错，设备就连不上 Telegraf，数据收不到。

## 5.3 为什么要强调时区和时间

- gRPC 遥测数据带时间戳，如果设备时间不对，InfluxDB 里存的数据时间就是错的
- Grafana 按时间轴画图时，数据会偏移、对不齐
- TLS / 证书场景下时间错误直接握手失败（虽然 gRPC-tcp 是明文，但最佳实践仍然要配好）

## 5.4 XPath 路径的结构理解

`/process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds`

- `process-cpu-ios-xe-oper`：YANG 模块名（Cisco 原生的 CPU 操作状态模块）
- `cpu-usage` → `cpu-utilization` → `five-seconds`：模块下的数据层级，最终取 5 秒平均 CPU 利用率
- 这个路径是用 YANGSuite 工具浏览设备 YANG 模型树查到的，不是凭记忆写的

## 5.5 数据流向验证

配置完成后，数据从设备到 Grafana 的完整链路：

```
C8Kv（每10秒）
  → gRPC推送到 10.10.1.205:57000
  → Docker端口映射 → Telegraf容器
  → Telegraf解析kvGPB → 写入InfluxDB:8086
  → Grafana查询InfluxDB出图
```

# 6 查看 telemetry 订阅者状态

1、查看订阅整体状态
```
show telemetry ietf subscription 666
```
```
C8Kv1#show telemetry ietf subscription 666
ID    Type         State    State Description
666   Configured   Valid    Subscription validated
```

| 输出字段                                         | 中文释义                              |
| -------------------------------------------- | --------------------------------- |
| `ID` = 666                                   | 订阅编号                              |
| `Type` = Configured                          | 类型为 "已配置"（说明是设备本地配置的 Dial-out 订阅） |
| `State` = **Valid**                          | 状态为 "有效"—— 订阅配置本身语法正确、YANG 路径合法   |
| `State Description` = Subscription validated | 描述：订阅已通过校验                        |

2、查看接收端连接详情
```
show telemetry ietf subscription 666 receiver
```
```
C8Kv1#show telemetry ietf subscription 666 receiver
Telemetry subscription receivers detail:

  Subscription ID: 666
  Name: grpc-tcp://10.10.1.205:57000
  Connection: 2
  State: Connected
  Explanation:
```

|输出字段|中文释义|
|---|---|
|`Subscription ID: 666`|订阅编号|
|`Name: grpc-tcp://10.10.1.205:57000`|接收端地址 ——gRPC TCP 协议，目标 IP `10.10.1.205`，端口 `57000`|
|`Connection: 2`|当前连接数为 2（设备与采集端之间建立的 gRPC 连接数）|
|`State: **Connected**`|**关键状态：已连接**—— 设备成功和 Telegraf 完成 TCP 三次握手并建立 gRPC 会话|
|`Explanation:`|解释信息为空（正常状态，无错误）|

## 6.1 排错逻辑：两个命令分别看什么

这两个命令是 MDT 实验排错的核心工具，各司其职：

|排错阶段|使用命令|看什么|正常结果|
|---|---|---|---|
|**第一步：配置对不对**|`show telemetry ietf subscription 666`|State 是否为 Valid|Valid（配置语法 / 路径正确）|
|**第二步：连上采集端没**|`show telemetry ietf subscription 666 receiver`|State 是否为 Connected|Connected（TCP/gRPC 连接成功）|

> 常见错误状态对照：
> 
> - State = `Invalid`：YANG 路径写错了，或 netconf-yang 没开
> - State = `Connecting`：正在连，可能是网络不通或 Telegraf 没启动
> - State = `Disconnected`：连接断了，检查 Docker 端口映射、Telegraf 服务、防火墙
> - State = `Failed`：协议不匹配（比如设备配 grpc-tcp，Telegraf 配成了 tcp）

## 6.2 为什么要看 Connection: 2

gRPC 基于 HTTP/2，一条逻辑连接底层可能有多路复用的子流；显示 Connection: 2 说明设备和 Telegraf 之间正常建立了双向通道，不是单方向尝试。

## 6.3 排错经验总结（对应右侧标注）

当 Grafana 看不到数据时，按这个顺序排查：

1. 设备上 `show telemetry ietf subscription 666` → 确认 State 是 Valid（配置层）
2. 设备上 `show telemetry ietf subscription 666 receiver` → 确认 State 是 Connected（网络连接层）
3. 登录 Telegraf 所在服务器，`netstat -an | grep 57000` → 确认端口在监听
4. 检查 Docker `docker ps` → 确认容器在运行、端口映射正确
5. 检查 Telegraf 日志 → 确认数据已接收并写入 InfluxDB
6. 检查 InfluxDB → 确认数据库里有数据
7. 检查 Grafana 数据源和时间范围

> 一句话：**Valid 只代表配置没错，Connected 才代表数据真的能推过去。** 很多人配完只看到 Valid 就以为成功了，其实接收端根本连不上。


# 7 配置案例
## 7.1 路由器配置

1、配置telemetry
```
!
conf t
!
netconf-yang
!
telemetry ietf subscription 666
 encoding encode-kvgpb
 filter xpath /process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds
 stream yang-push
 update-policy periodic 1000
 receiver ip address 192.168.31.208 57000 protocol grpc-tcp
!
telemetry ietf subscription 667
 encoding encode-kvgpb
 filter xpath /memory-ios-xe-oper:memory-statistics/memory-statistic
 stream yang-push
 update-policy periodic 1000
 receiver ip address 192.168.31.208 57000 protocol grpc-tcp
!
telemetry ietf subscription 671
 encoding encode-kvgpb
 filter xpath /interfaces-ios-xe-oper:interfaces/interface/statistics
 stream yang-push
 update-policy periodic 1000
 receiver ip address 192.168.31.208 57000 protocol grpc-tcp
!
```

2、配置时区时间
```
! 1. 正确配置时区（北京时间，东8区）
no clock timezone
clock timezone CST 8

! 2. 配置NTP同步（或者手动设置正确时间）
clock set 23:35:00 Oct 30 2026

! 3. 确认时间
show clock
```

## 7.2 查看 telemetry 订阅者状态

```
C8Kv1#show telemetry ietf subscription 666         
C8Kv1#show telemetry ietf subscription 666 detail
C8Kv1#show telemetry ietf subscription 666 receiver
```
```
C8Kv1#show telemetry ietf subscription 666      
ID         Type       State      State Description
666        Configured Valid      Subscription validated                                      

C8Kv1#show telemetry ietf subscription 666 detail
Telemetry subscription detail:

  Subscription ID: 666
  Type: Configured
  State: Valid
  Stream: yang-push
  Filter:
    Filter type: xpath
    XPath: /process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds
  Update policy:
    Update Trigger: periodic
    Period: 1000
  Encoding: encode-kvgpb
  Source VRF: 
  Source Address: 
  Notes: Subscription validated

  Named Receivers:
    Name                                              Last State Change  State                 Explanation                                                   
    -------------------------------------------------------------------------------------------------------------------------------------------------------
    grpc-tcp://192.168.31.208:57000                   10/31/26 07:02:41  Connected                                                                           


C8Kv1#show telemetry ietf subscription 666 receiver
Telemetry subscription receivers detail:

  Subscription ID: 666
  Name: grpc-tcp://192.168.31.208:57000
  Connection: 5
  State: Connected
  Explanation: 


C8Kv1#
```

## 7.3 查看Telegraf配置

```
[[inputs.cisco_telemetry_mdt]]
 transport = "grpc"
 service_address = ":57000"
```

## 7.4 InfluxDB查看数据

![[Pasted image 20261030234631.png]]

## 7.5 grafana查看数据

![[Pasted image 20261030234652.png]]
