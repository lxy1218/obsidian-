---
笔记版本: "1.0"
创建时间: 2026-10-27
修订时间: 2026-10-30
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 IOS XE

|英文原文|中文翻译 / 释义|
|---|---|
|IOS XE is divided into multiple components to achieve modularity and portability of features.|IOS XE 被拆分为多个组件，以实现功能的模块化与跨平台可移植性。|
|A low-level Linux kernel was introduced to provide CPU load balancing and memory management and to enhance hardware resource management.|引入了底层 Linux 内核，用于提供 CPU 负载均衡、内存管理能力，并增强硬件资源的调度与管理。|
|Cisco IOS now runs as a modular process on top of the Linux kernel (known as Cisco IOSd).|传统的 Cisco IOS 现在以模块化进程的形式运行在 Linux 内核之上，这个进程被称为 **Cisco IOSd**。|
|All API services on IOS XE are part of the essentials or base-level license.|IOS XE 上的所有 API 服务，在最基础的 Essentials（基础版）授权中即已包含，无需额外购买高级 License。|

## 1.1 IOS XE 架构的本质变革：从 "单体专用内核" 到 "Linux 上的分布式进程"

这是 Cisco 从传统 IOS 向新一代网络操作系统演进的核心分界点，也是 NetDevOps 能够落地的底层基础：

- **传统 Classic IOS**：单体内核 + 单进程紧耦合架构，所有功能（路由、交换、管理）都跑在同一个自研内核和同一进程空间里，一个功能崩溃可能导致整台设备重启
- **IOS XE**：底层是标准 Linux 内核，传统 IOS 功能被改造成一个名为 `IOSd` 的用户态进程运行在 Linux 之上；其他功能（托管应用、API 服务、数据库）作为独立进程 / 容器并行运行，互不影响

## 1.2 引入 Linux 内核的三大收益

|收益|技术意义|运维价值|
|---|---|---|
|CPU 负载均衡|多核调度，多任务并行处理|提升设备性能，API 服务不会阻塞数据转发面|
|内存管理增强|标准 Linux 虚拟内存机制|可承载更大规模的路由表、更丰富的服务|
|硬件资源统一管理|通用 OS 资源调度框架|支撑容器、托管应用等扩展能力|

## 1.3 Cisco IOSd 的关键意义

`IOSd` 是整个 IOS XE 的**数据面与控制面核心进程**—— 传统 IOS 的路由协议（OSPF、BGP）、交换芯片转发、ACL 匹配等核心功能全部封装在这个进程里：

- 它只是 Linux 上的一个普通用户态进程，**不是内核**
- 它崩溃后可以由 Linux 系统自动重启，不影响 Linux 内核和其他托管应用
- 这就是 IOS XE 高可用性（HA）的基础：控制面进程故障可快速恢复，数据转发面不中断

# 2 Model Driven Telemetry（模型驱动遥测，简称 MDT）

| 英文原文                                                                                                                                                                                                           | 中文翻译 / 释义                                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Telemetry is defined as the automated communications process by which measurements and other data are collected at remote locations and transmitted to receiving equipment for monitoring.                     | 遥测（Telemetry）是一种自动化通信过程：在远程位置采集测量值及其他数据，并传输到接收端设备进行监控。                                                                                   |
| The word is derived from the Greek roots tele, meaning "remote", and metron, meaning "measure".                                                                                                                | 该词源自希腊语词根：`tele` 意为 "远程"，`metron` 意为 "测量"。                                                                                               |
| In the context of Cisco IOS XE, the networking devices are remote devices that transmit operational, configuration, and event information to remote data collectors.                                           | 在 Cisco IOS XE 场景中，网络设备作为远端数据源，向采集端发送三类信息：<br>· **operational**（运行状态与指标数据）<br>· **configuration**（配置数据）<br>· **event information**（事件信息） |
| Model Driven Telemetry (MDT) provides a mechanism to stream data from an MDT-capable device to a destination receiver.                                                                                         | 模型驱动遥测（MDT）提供了一种数据流式传输机制，将支持 MDT 的设备上的数据持续推送至指定接收端。                                                                                      |
| It uses a new approach for network monitoring in which data is streamed from network devices continuously using a push model and provides near-real-time access to operational statistics for monitoring data. | 它采用全新的网络监控方式：基于 **Push（推送）模型**，设备持续向采集端流式发送数据，实现**近实时**的运行状态统计访问。                                                                        |
| Applications can subscribe to specific data items they need by using standards-based YANG data models over open protocols.                                                                                     | 应用层可以通过**标准化的 YANG 数据模型**、基于开放协议，订阅自己需要的特定数据项。                                                                                           |
| Structured data is published at a defined cadence or on-change, depending on the subscription criteria and data type.                                                                                          | 结构化数据的发布方式有两种，由订阅条件和数据类型决定：<br>· 按**固定时间周期**（cadence）定时上报<br>· **变化时触发**（on-change）即发生变更才上报                                              |

| 元素             | 含义                                                    |
| -------------- | ----------------------------------------------------- |
| MDT 网络拓扑图标     | 代表模型驱动遥测数据源（网络设备）                                     |
| T / I / G 三个图标 | 对应 **TIG 技术栈**：Telegraf（采集）、InfluxDB（存储）、Grafana（可视化） |
| 蓝色鲸鱼图标         | 代表容器化部署（Docker），对应前页 IOS XE Hosted Apps 容器能力          |

1. **PUSH（推送）+ Stream Data（流数据）**—— 设备主动推送，数据流式传输
2. **Near-real-time（近实时）**—— 数据延迟低到秒级
3. **支持订阅特定数据**—— 按需订阅，不要全量数据
4. **标准的 YANG 数据模型**—— 基于标准化模型，厂商互操作
5. **可以基于时间间隔或者按需**—— 定时上报 / 变更触发两种模式

## 2.1 MDT 与传统 SNMP 轮询的本质区别

这是 NetDevOps 监控方向最核心的范式转变：

|对比维度|传统 SNMP 轮询|Model Driven Telemetry (MDT)|
|---|---|---|
|数据模型|私有 MIB，碎片化，解析复杂|标准 YANG 模型，结构化强|
|通信模式|Pull（采集端主动轮询）|Push（设备主动推送）|
|实时性|分钟级轮询，延迟高|近实时（亚秒～秒级）|
|数据效率|全量轮询，大量无效流量|按需订阅，只发需要的数据|
|协议开销|SNMP 报文解析慢、开销大|gRPC/TCP 长连接，高效二进制编码|
|数据格式|明文 OID 数字，需翻译|JSON/Protobuf 结构化数据|

## 2.2 MDT 的三大上报数据类型

对应网络运维监控的三个核心维度：

- **Operational（运行指标）**：接口流量、CPU / 内存利用率、邻居状态、路由数量等性能数据 —— 用于容量监控、告警
- **Configuration（配置数据）**：设备当前运行配置的变化 —— 用于配置合规审计、变更追踪
- **Event（事件数据）**：接口 Up/Down、邻居建立 / 断开、进程崩溃等实时事件 —— 用于故障告警

## 2.3 YANG 数据模型的关键地位

- YANG 是 IETF 标准化的网络数据建模语言，是 NETCONF/RESTCONF/gNMI 的数据描述基础
- MDT 之所以叫 **"Model Driven"（模型驱动）**，就是因为它不是随便发什么数据都行，而是严格按照 YANG 模型定义的路径（XPath）来订阅数据
- 这意味着同一个 YANG 模型可以跨厂商复用，是实现多厂商统一监控的基础

## 2.4 两种上报模式的适用场景

|上报模式|工作机制|典型场景|
|---|---|---|
|**周期上报（cadence）**|无论数据是否变化，按固定时间间隔（如 10s、30s）持续推送|流量统计、CPU 利用率等需要持续趋势分析的指标|
|**变更上报（on-change）**|只在数据发生变化时才推送一次，无变化不发送|接口状态、邻居状态、配置变更等事件类数据，节省带宽|

## 2.5 MDT 与 TIG 技术栈的对接关系（课程主线）

这一页把前面讲的所有工具串起来了，形成完整的监控闭环：

```
Cisco IOS XE 设备（MDT 数据源）
        │  gRPC/TCP 推送
        ▼
Telegraf（采集接收端，解析 MDT 二进制数据）
        │
        ▼
InfluxDB（时序数据库存储指标）
        │
        ▼
Grafana（可视化大盘、告警）
```

- Telegraf 内置 MDT/gNMI 输入插件，可以直接接收 Cisco 设备推送的遥测数据
- 这就是为什么前一页要专门讲 IOS XE 的 Linux 内核 + 容器架构 ——MDT 是 IOS XE 才能提供的现代监控能力，传统 Classic IOS 根本不支持

# 3 Architecture and databases（架构与数据库）

1、传统的监控方案没法满足新时代的需求

| 英文原文                                                                                                                                                                                                            | 中文翻译 / 释义                                                     |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Automation solutions based on CLI and SNMP have over time proven to be incomplete, inefficient, and hard to scale and maintain.                                                                                 | 基于 CLI 和 SNMP 的自动化方案，长期实践证明存在三大缺陷：能力不完整、效率低下、难以规模化扩展和维护。      |
| New requirements in terms of speed, scale, fault isolation, forensic analysis, and near-real-time data availability are making legacy monitoring solutions insufficient for most organizations.                 | 在**速度、规模、故障隔离、根因分析、近实时数据可用性**这五个新需求维度上，传统监控方案已经无法满足绝大多数企业的要求。 |
| MDT provides a more detailed, secure, and scalable method to ensure visibility and provide alerting systems with the needed data.                                                                               | MDT 提供了一种更精细、更安全、更易扩展的方式，确保网络可视化能力，并为告警系统提供所需数据。              |
| Network data collection for today's high-density platforms and scale is becoming a tedious task for monitoring and troubleshooting.                                                                             | 面对当今高密度平台和大规模网络，数据采集对监控和故障排查来说正变得越来越繁重。                       |
| There is a need to collect operational data from different devices in the network and store it in a centralized location, so that cross-functional groups can collaboratively work to analyze and fix an issue. | 需要从网络中不同设备采集运行数据，并集中存储到统一位置，以便跨职能团队协同分析、定位和解决问题。              |

| 图示元素                                    | 中文释义                                                                                                                                       |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| **Dial In**                             | 接入模式（采集端主动连入设备）：Collector establishes a connection to the device then subscribes to telemetry (pub/sub)—— 采集端主动与设备建立连接，然后订阅遥测数据（发布 / 订阅模式） |
| **Dial Out**                            | 外发模式（设备主动推出数据）：Telemetry is pushed from the device to the collector based off configuration (push)—— 设备根据配置，主动将遥测数据推送到采集端（推送模式）            |
| **Publication/Subscription**            | 发布 / 订阅模式（消息中间件设计思想）                                                                                                                       |
| **HTTP GET / over gRPC tunnels**        | HTTP GET 请求 / 基于 gRPC 隧道传输                                                                                                                 |
| **四大协议（绿色框）**                           | 1. **NETCONF**（双向）<br>2. **RESTCONF**（双向）<br>3. **gNMI**（双向）<br>4. **gRPC**（Dial-out 外发）                                                   |
| **YANG Data Models**                    | YANG 数据模型（标准化数据建模语言）                                                                                                                       |
| **OpenConfig / Cisco Native**           | 开放配置模型 / Cisco 私有原生模型                                                                                                                      |
| **Configuration and Operation**         | 配置数据 + 运行数据                                                                                                                                |
| **Device Features**                     | 设备功能模块：BGP、QoS、ACL 等路由交换协议与特性                                                                                                              |
| **SNMP**                                | 简单网络管理协议（传统方案，仍保留兼容）                                                                                                                       |
| **Intent-based Network Infrastructure** | 基于意图的网络基础设施（左下角）                                                                                                                           |

| 原文                                                 | 中文翻译 / 释义                        |
| -------------------------------------------------- | -------------------------------- |
| XML, JSON, proto and kvGPB encoding                | 支持四种编码格式：XML、JSON、Protobuf、kvGPB |
| Consistent YANG data models between interfaces     | 不同管理接口之间使用统一一致的 YANG 数据模型        |
| On-change event and time-based publication options | 支持两种发布方式：变更触发事件上报、按时间周期定时上报      |

| 原文                                                                                                                                                                                                                           | 中文翻译 / 释义                                                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| kvGPB (Key-Value Google Protocol Buffers) is Cisco 在 Model-Driven Telemetry 中针对 gRPC 传输设计的专用编码格式。它依然使用 Protocol Buffers 作为底层的二进制封装机制，但将每条 Telemetry 数据封装成一系列的 "键 - 值对"（key/value）消息单元（self-describing），以便接收端无需事先加载完整的 models | kvGPB（键值对版 Google Protocol Buffers）是 Cisco 在 MDT 中专为 gRPC 传输设计的专用编码格式：底层仍基于 Protobuf 二进制封装，但将每条遥测数据拆成一系列 "键 - 值对" 自描述单元，接收端无需预先加载完整的 YANG 模型即可解析数据，大幅降低采集端的复杂度。 |

## 3.1 为什么需要 MDT：传统 SNMP/CLI 的五大痛点

这是理解 MDT 价值的出发点，课程反复强调：

- **速度不够**：SNMP 轮询分钟级，无法支撑秒级故障定位
- **规模不够**：万级设备规模下，SNMP 轮询对采集端和设备都是巨大负担
- **故障隔离差**：一台设备出问题可能拖垮整个监控系统
- **根因分析弱**：SNMP 只有零散 OID，缺乏结构化关联数据
- **近实时性差**：无法支撑动态业务的实时感知

## 3.2 MDT 两种工作模式：Dial In vs Dial Out

这是部署 MDT 时必须掌握的核心选择：

| 对比维度 | Dial In（接入模式）         | Dial Out（外发模式）        |
| ---- | --------------------- | --------------------- |
| 连接方向 | 采集端主动连接设备             | 设备主动连接采集端             |
| 配置位置 | 在采集端配置设备列表和订阅项        | 在设备上配置采集端地址和订阅项       |
| 设备规模 | 适合中小规模、采集端统一管理        | 适合大规模、设备侧配置推送         |
| 网络要求 | 采集端必须能访问所有设备管理 IP     | 设备必须能访问采集端 IP（设备主动出站） |
| 典型协议 | NETCONF、RESTCONF、gNMI | gRPC                  |
| 运维特点 | 新增设备只需在采集端加配置         | 新增设备需要在每台设备上配推送目标     |

> NetDevOps 实践中，**Dial Out + gRPC** 是 Cisco MDT 最主流的生产部署方式，因为大规模网络下逐台设备配置推送目标更易标准化，且设备主动出站更容易穿透防火墙。

## 3.3 四大管理协议的定位与关系

这页的 "四大协议" 是网络自动化方向的核心知识图谱：

| 协议           | 全称                                | 传输层           | 数据模型            | 主要用途                       | 双向性         |
| ------------ | --------------------------------- | ------------- | --------------- | -------------------------- | ----------- |
| **NETCONF**  | Network Configuration Protocol    | SSH (TCP/830) | YANG            | 配置下发、批量管理                  | 双向（配置 + 遥测） |
| **RESTCONF** | REST-like Configuration Protocol  | HTTP/HTTPS    | YANG + JSON     | API 化配置管理，RESTful 风格       | 双向          |
| **gNMI**     | gRPC Network Management Interface | gRPC/HTTP2    | YANG + Protobuf | Google 主导的新一代高性能遥测与配置接口    | 双向          |
| **gRPC**     | gRPC Remote Procedure Call        | HTTP/2        | Protobuf        | Cisco MDT Dial Out 的专用传输通道 | 外发推送        |

> 关键区分：NETCONF/RESTCONF 偏配置管理，gNMI/gRPC 偏遥测数据采集；gNMI 是标准组织（OpenConfig）主推的，gRPC Dial Out 是 Cisco 私有的 MDT 推送方式。

## 3.4 YANG 模型的两大体系

|模型体系|特点|适用场景|
|---|---|---|
|**OpenConfig**|运营商、互联网厂商联合制定的厂商无关标准模型|多厂商统一监控、跨厂商自动化|
|**Cisco Native**|Cisco 私有的原生 YANG 模型|需要调用 Cisco 设备特有功能时|

> 学习建议：日常监控优先用 OpenConfig 模型，因为它跨厂商通用；只有需要 Cisco 私有特性时才用 Native 模型。

## 3.5 kvGPB 编码的工程价值

这是 Cisco MDT 能够大规模落地的关键设计：

- 传统 gNMI 要求采集端预先加载完整 YANG 模型才能解析 Protobuf 数据，模型版本不一致就会解析失败
- kvGPB 把每条数据拆成自描述的键值对，采集端不需要提前加载模型，收到什么就能解析什么
- 这大幅降低了 Telegraf 等采集端的开发和维护难度，也是 TIG 技术栈能快速对接 Cisco MDT 的原因

## 3.6 与课程技术栈的闭环

这一页把整个监控链路的架构讲透了：

```
网络设备（IOS XE）
  ├─ Dial In：采集端通过 NETCONF/RESTCONF/gNMI 连入订阅
  └─ Dial Out：设备通过 gRPC/kvGPB 主动推送到采集端
        │
        ▼
  Telegraf（采集端，解析 kvGPB）
        │
        ▼
  InfluxDB（时序数据库集中存储）
        │
        ▼
  Grafana（可视化 + 告警）
```

最终目标：**集中存储 + 跨团队协同分析**，这就是现代网络可观测性（Observability）的完整架构。

# 4 Dial-out vs Dial-in（外发模式 vs 接入模式）

1、左右两侧红色 / 绿色框

|位置|原文|中文释义|
|---|---|---|
|左上红色框|不适合使用负载均衡|Dial-in 模式不能做负载均衡|
|右上红色框|适合使用负载均衡|Dial-out 模式可以做负载均衡|
|左上绿色框|the subscriber and receiver are always the same entity|订阅者和接收者是同一个实体（Dial-in 模式下）|

2、中间对比表（核心）

| 对比项            | Dial-In（动态模式）                                                          | Dial-Out（静态 / 配置模式）                                                                 |
| -------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| **接口协议**       | NETCONF、gNMI                                                           | gRPC                                                                                |
| **数据发送方向**     | Telemetry updates are sent to the initiator subscriber（遥测更新发送给发起订阅的一方） | Telemetry updates are sent to the specified receiver/collector（遥测更新发送给指定的接收器 / 采集端） |
| **订阅生命周期**     | 订阅的生命周期与创建它的连接（会话）绑定，通过该连接发送遥测更新；**running-config 中不会看到任何配置变化**        | 订阅是 running-config 的一部分配置；它会一直保留在设备配置中，直到该配置被删除                                     |
| **设备重启 / 倒换后** | 设备 reload 后，Dial-in 订阅需要**重新发起**；因为有状态倒换（SSO）过程中已建立的连接 / 会话会被中断        | Dial-out 订阅是设备配置的一部分；有状态倒换、网络中断或采集端故障恢复后，设备会**自动重连**采集端                             |
| **订阅 ID**      | 订阅成功建立时**动态生成**                                                        | 订阅 ID 是**固定的**，作为配置的一部分在设备上手工指定                                                     |

3、底部 TCP 三次握手示意图

| 图示              | 连接方向                                                  | 主动方        | 紫色标注                 |
| --------------- | ----------------------------------------------------- | ---------- | -------------------- |
| 左图 **Dial-out** | switch → collector（SYN/SYN+ACK/ACK 全由 switch 主动发起）    | 网络设备主动连采集端 | 左侧紫色框：**主流协议: gNMI** |
| 右图 **Dial-in**  | collector → switch（SYN/SYN+ACK/ACK 全由 collector 主动发起） | 采集端主动连网络设备 | 右侧紫色框：**主流协议: gRPC** |
⚠️ **注意**：此处紫色框标注与上方表格存在对应错位 —— 按标准定义，**Dial-in 主流协议是 gNMI/NETCONF，Dial-out 主流协议是 gRPC**。PPT 底部紫色框在视觉上放反了位置，学习时以上方对比表为准。

## 4.1 两种模式的本质区别：谁主动发起连接？

这是最根本的判断标准，决定了后续所有运维差异：

|维度|Dial-In（接入模式）|Dial-Out（外发模式）|
|---|---|---|
|谁主动建 TCP 连接|**采集端（collector）** 主动连设备|**网络设备（switch）** 主动连采集端|
|协议|NETCONF（SSH/830）、gNMI（HTTP/2）|gRPC（HTTP/2）|
|配置存哪|不存配置，连接建立时动态订阅|写进 running-config，永久生效|
|重启后|采集端需要重新发起订阅|设备配置还在，自动重连|
|订阅 ID|动态分配|手工指定固定值|

## 4.2 为什么 Dial-in 不适合负载均衡，Dial-out 适合？

这是这页最关键的运维结论：

- **Dial-in 不能负载均衡**： 订阅和连接是绑定的 —— 采集端 A 通过 gNMI 连上来建立了订阅，数据就只往 A 这条连接发。如果采集端集群做负载均衡，连接被切到另一台采集端，原来的订阅就丢了，数据中断。本质上是 "会话粘性" 要求。
- **Dial-out 可以负载均衡**： 设备上配了采集端集群的虚拟地址（或多个采集端地址），数据推到哪个 collector 都行；collector 是无状态接收方，设备侧配置独立维护订阅，换一台 collector 接收不影响设备侧订阅配置。这就是为什么大规模生产环境首选 Dial-out。

## 4.3 生产环境选型建议（NetDevOps 实践）

|场景|推荐模式|原因|
|---|---|---|
|万级设备大规模网络监控|**Dial-out + gRPC**|设备自动重连、支持负载均衡、配置持久化，运维成本最低|
|少量设备、临时调试、按需订阅|**Dial-in + gNMI**|灵活，采集端想订阅什么就订阅什么，不用逐台设备配|
|多采集端高可用集群|**Dial-out**|天然支持负载均衡和故障切换|
|需要和配置管理（NETCONF）共用通道|**Dial-in**|配置下发和遥测订阅走同一个 NETCONF/gNMI 会话，省连接|

## 4.4 与课程 TIG 栈的对接

- Telegraf 作为采集端，既可以配置成 Dial-in 模式（主动用 gNMI 连 Cisco 设备订阅），也可以配置成 Dial-out 接收端（监听 gRPC 端口等设备推数据过来）
- 生产环境主流做法：**Telegraf 集群以 Dial-out 接收端方式部署**，Cisco 设备上配置 gRPC 推送目标指向 Telegraf 集群的负载均衡地址，实现高可用大规模遥测接入

## 4.5 一句话记忆

> **Dial-in = 采集端上门点菜（动态、不持久、不能负载均衡）；Dial-out = 设备主动送货上门（静态配置、自动重连、支持负载均衡）。**




















# 5 导入dashboard


![[Pasted image 20261027181220.png]]




![[Pasted image 20261027200801.png]]



![[Pasted image 20261027200904.png]]





