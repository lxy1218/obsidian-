---
笔记版本: "1.0"
创建时间: 2026-10-30
修订时间: 2026-11-01
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 gNMI背景
## 1.1 gNMI 基础定义

**gNMI（gRPC Network Management Interface，gRPC 网络管理接口）** 是由 **OpenConfig 联盟**（Google、AT&T、Verizon 等主导）推出的网络管理标准接口，基于 gRPC 框架和 YANG 数据模型，提供配置管理、遥测、操作查询等全功能网络自动化能力。

> 与 gRPC 的区别：前面讲的 Cisco gRPC MDT 只是**遥测推送**（只发数据），而 gNMI 是**完整的管理接口**（既能配设备、又能查数据、还能订阅遥测）。

## 1.2 gNMI 的四大核心服务

gNMI 定义了一组标准 RPC 服务，这是它区别于 Cisco 私有 gRPC 的关键：

|服务名|功能|对应网络操作|
|---|---|---|
|**Get**|获取设备数据|查询运行状态、配置、统计信息|
|**Set**|修改设备配置|下发配置、创建 / 删除 / 更新配置项|
|**Subscribe**|订阅遥测数据|类似 MDT，采集端订阅后设备流式推送指标|
|**Capabilities**|查询设备能力|设备支持哪些 YANG 模型、gNMI 版本、编码格式|

> 对比 gRPC：Cisco 的 `grpc-tcp` 只做 Subscribe（推送遥测），没有 Get/Set/Capabilities；gNMI 是全功能的。

## 1.3 gNMI vs gRPC MDT 核心对比

|对比维度|gRPC MDT（Cisco 私有）|gNMI（OpenConfig 标准）|
|---|---|---|
|模式|Dial-out（设备主动推）|Dial-in（采集端主动连）|
|功能范围|仅遥测推送|Get + Set + Subscribe + Capabilities|
|数据模型|Cisco Native YANG 为主|OpenConfig YANG 为主（跨厂商通用）|
|安全机制|明文（Plain text）|TLS 证书加密|
|标准化|Cisco 私有实现|OpenConfig/IETF 标准|
|跨厂商|仅 Cisco|支持 Cisco、Juniper、Arista、诺基亚等多厂商|
|Cisco 起始版本|16.10+|16.12+|

## 1.4 gNMI 的 Dial-in 特性

结合前面讲的 Dial-in vs Dial-out：

- gNMI 是 **Dial-in 模式**：采集端（Telegraf / 监控平台）主动连接设备的 gNMI 端口（默认 9339），然后发起 Subscribe 订阅
- 订阅是**会话级**的：连接断了订阅就没了，不写进设备配置
- 优点：新增采集端不用逐台设备改配置，在采集端加设备 IP 就行
- 缺点：不支持负载均衡（会话粘性），大规模部署不如 Dial-out 灵活

## 1.5 为什么课程要在 gRPC 之后讲 gNMI

这是技术演进的主线：

```
SNMP（旧）→ NETCONF/YANG（配置管理）→ gRPC MDT（Cisco 私有遥测）→ gNMI（标准遥测+配置）
```

- gRPC MDT 解决了 Cisco 自家设备的遥测问题，但它是 Cisco 私有的
- gNMI 是行业标准，未来方向是用一套 gNMI 接口管理多厂商设备，不再需要 Cisco 一套、Juniper 一套
- 这也是 NetDevOps 的终极目标：**厂商无关的统一自动化**

# 2 gNMI介绍

1、gNMI介绍

| 原文                                                             | 中文释义                                                                                |
| -------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| OpenConfig gNMI 是由谷歌开发的 gRPC 网络管理接口。                           | gNMI 全称 gRPC Network Management Interface，由 Google 联合 OpenConfig 联盟主导开发，基于 gRPC 框架。 |
| gNMI 提供了一种机制，用于安装、操作和删除网络设备的配置，并查看操作数据。                        | gNMI 是全功能管理接口：不仅能查数据（遥测），还能下发、修改、删除配置，是完整的网络自动化接口。                                  |
| 通过 gNMI 提供的内容可以使用 YANG 进行建模，并按照 RFC 7951 的标准使用 JSON_IETF 进行编码。 | 数据建模用 YANG，编码格式遵循 RFC 7951 标准的 JSON_IETF。                                           |

2、**JSON_IETF（也称为 IETF JSON）**
与普通 JSON 有关键区别，主要体现在它如何表示 YANG 模型中的数据。这种编码方式基于 RFC 7951 标准制定，旨在为 YANG 数据模型提供一种标准的 JSON 表示形式。

3、大接口完整对比表（核心）

|对比项|NETCONF|gRPC (Dial-Out)|gNMI|
|---|---|---|---|
|**最低 IOS XE 版本**|16.6|16.10|Dial-In: 16.12Dial-Out: 17.11|
|**推荐版本**|17.12|17.12|Dial-In: 17.12|
|**遥测方向**|Dial-In，IOS XE 是 server|Dial-Out，IOS XE 是 client|Dial-In，IOS XE 是 server；Dial-Out 走 gRPC Tunnel|
|**配置方式**|按会话动态配置（不持久化）|静态配置（写进 running-config）|按会话动态配置（不持久化）|
|**采集端角色**|Client|Server|Client|
|**编码格式**|XML|KV GPB|JSON_IETF + PROTO|
|**安全机制**|SSH + PKI 证书 或 密码|mTLS 或 明文|mTLS 证书；或 mTLS 证书 + 用户名密码双重认证|
|**传输协议**|SSH|HTTP/2|HTTP/2|
|**数据模型**|YANG|YANG|YANG|

Network architecture, security posture and policy, YANG data modules, tools and language preferences are some considerations when leveraging the various MDT interfaces.
翻译：在选择使用哪种 MDT 接口时，需要综合考虑网络架构、安全策略、YANG 数据模块、工具链和语言偏好等因素。

## 2.1 gNMI 的关键新特性（对比前面讲的 gRPC MDT）

|特性|gRPC MDT|gNMI|意义|
|---|---|---|---|
|功能范围|仅遥测推送|配置管理 + 遥测 + 能力查询|gNMI 是完整的管理接口，不只是监控|
|编码|KV GPB（Cisco 私有）|JSON_IETF + PROTO（RFC 7951 标准）|标准化，跨厂商通用|
|安全|明文或 mTLS|mTLS 证书 + 可选用户名密码|安全性最高，适合生产|
|模式|仅 Dial-Out|支持 Dial-In（16.12+）和 Dial-Out（17.11+）|两种模式都有，更灵活|

## 2.2 为什么 gNMI 也支持 Dial-Out 了？

表格里 gNMI 的最低版本写了两个：

- Dial-In: 16.12（最早只支持采集端主动连）
- Dial-Out: 17.11（新版本也支持设备主动推）

这说明 Cisco 在 17.11 之后把 gNMI 也扩展了 Dial-out 能力，因为大规模生产环境确实需要设备主动推送。未来 gNMI 很可能会取代 Cisco 私有的 grpc-tcp，成为统一的遥测标准。

## 2.3 JSON_IETF vs 普通 JSON 的区别

左侧白色框专门讲了这个，是 gNMI 编码的核心：

- 普通 JSON：就是键值对字符串，不理解 YANG 模型的数据类型
- JSON_IETF：严格按照 YANG 模型定义来编码，数据类型（整数、枚举、时间戳、Leaf-list 等）都有标准表示方式
- 标准来源：RFC 7951
- 好处：不同厂商、不同工具用 JSON_IETF 编码后，数据可以互相解析，不会出现 "各家 JSON 格式不一样" 的问题

## 2.4 三种安全机制对比（生产环境选型关键）

|接口|安全方式|适用场景|
|---|---|---|
|NETCONF|SSH + 密码 / 证书|传统管理通道，加密成熟|
|gRPC MDT|明文 或 mTLS|实验 / 内网可信环境|
|gNMI|mTLS 证书 + 可选双因子|生产环境、多厂商、安全合规要求高|

> 这就是为什么前面实验强调 "一定要配置好时区和时间"——mTLS 证书校验依赖设备时间准确，时间不对证书有效期校验会失败。

## 2.5 选型决策建议（对应右侧那段话）

实际工作中怎么选 MDT 接口？按这个逻辑：

- **快速实验、内网可信**：gRPC Dial-Out（配置简单、明文、不用搞证书）
- **多厂商统一监控**：gNMI Dial-In（标准 OpenConfig 模型、跨厂商）
- **生产大规模部署**：gNMI Dial-Out + mTLS（设备主动推、加密、支持负载均衡）
- **配置管理为主**：NETCONF（Ansible/Nornir 默认用的就是它）

## 2.6 一句话总结

> gNMI 是 OpenConfig 标准推出的 "全功能 gRPC 管理接口"，比 Cisco 私有 gRPC MDT 更标准、更安全、功能更全，是未来网络自动化和遥测的主流方向；课程实验用 gRPC 是因为配置简单好上手，生产环境最终会走向 gNMI。

# 3 全过程自动化

1、中心环形图：设备全生命周期四阶段

|阶段|绿色标注|英文原文|中文翻译 / 释义|
|---|---|---|---|
|**Day 0**|设备上线|Device Onboarding|设备初始化上线阶段|
|||Pre-boot Execution Environment|预启动执行环境（PXE，网络启动装系统）|
|||Zero Touch Provisioning|零接触部署（ZTP，设备开箱自动上线）|
|||Plug and Play|即插即用|
|||Provisioning Automation (python)|自动化部署（用 Python 脚本）|
|**Day 1**|设备配置|Device Configuration|设备配置阶段|
|||Model Driven Programmability|模型驱动可编程（基于 YANG 的自动化）|
|||Network Configuration Protocol (NETCONF)|网络配置协议|
|||RESTCONF|REST 风格配置协议|
|||YANG Data Models|YANG 数据模型|
|||gNMI + OpenConfig|gNMI 接口 + OpenConfig 标准模型|
|**Day 2**|设备监控|Device Monitoring|设备监控阶段|
|||Model Driven Telemetry|模型驱动遥测（MDT）|
||**红色框**|gNMI Dial-In|gNMI 接入模式|
|||gRPC Dial-Out|gRPC 外发模式|
|||NETCONF Dial-Out|NETCONF 外发模式|
|**Day N**|设备优化|Device Optimization|设备持续优化阶段|
|||Software Image Management|软件镜像管理（固件升级）|
|||Guest Shell|设备上的 Linux 沙箱环境|
|||On-Box Python|设备上直接跑 Python 脚本|
|||Application Hosting|应用托管（在设备上跑容器 / App）|
||**底部红框**|设备维护 GNOI|GNOI = gRPC Network Operations Interface（gRPC 网络操作接口，用于设备维护操作）|

## 3.1 这张图是整个 NetDevOps 的全景地图

前面讲的所有内容，在这张图里全部归位了 —— 网络设备从开箱到淘汰的完整生命周期，每个阶段对应不同的自动化工具和协议：

|阶段|做什么|核心工具 / 协议|课程对应内容|
|---|---|---|---|
|**Day 0 上线**|新设备开箱自动发现、自动初始化|ZTP、PXE、Python 自动化脚本|MDT 之前的设备部署环节|
|**Day 1 配置**|批量下发配置、标准化基线|NETCONF、RESTCONF、gNMI、YANG|Ansible/Nornir 配置自动化|
|**Day 2 监控**|实时采集指标、故障告警|MDT（gNMI/gRPC/NETCONF 三种模式）|Telegraf + InfluxDB + Grafana|
|**Day N 运维**|固件升级、设备内跑脚本、应用托管|Guest Shell、On-Box Python、容器、GNOI|IOS XE 容器化能力|

## 3.2 三种遥测模式的最终定位（红色框重点）

Day 2 阶段的三种 MDT 接口，就是前面几节课反复对比的内容：

- **gNMI Dial-In**：采集端主动连设备，标准 OpenConfig，未来趋势
- **gRPC Dial-Out**：设备主动推，Cisco 私有，实验用的就是这个
- **NETCONF Dial-Out**：老版本 NETCONF 也支持外发遥测，兼容方案

## 3.3 GNOI 是什么（底部红框新知识点）

图里最后出现的 **GNOI** 是课程还没展开的下一个主题：

- 全称：**gRPC Network Operations Interface**（gRPC 网络操作接口）
- 定位：和 gNMI 配套的设备维护操作接口
- 典型用途：设备重启、固件安装、文件传输、配置回滚、日志采集等运维操作
- 本质：gNMI 管 "配置和遥测"，GNOI 管 "设备操作和维护"，两者合起来就是完整的 gRPC 网络自动化体系

## 3.4 Day N 阶段的 "设备内自动化"

左下角三个能力是 IOS XE 架构图里 Hosted Apps 的具体落地：

- **Guest Shell**：IOS XE 内嵌的 Linux 沙箱，可以在设备里跑 Linux 命令
- **On-Box Python**：在设备本地直接执行 Python 脚本，做本地数据处理
- **Application Hosting**：在设备上跑 Docker 容器（比如直接在路由器上跑 Telegraf 采集代理）

> 这就是前面讲 IOS XE 架构时 "Hosted Apps 四个容器" 的实际意义 —— 不是抽象概念，是真的可以在网络设备里跑应用。

## 3.5 学习路线总结

这门课的技术脉络就是按这个生命周期展开的：

```
Day 0（设备部署）→ Day 1（配置自动化：Ansible/Nornir）→ Day 2（监控：Telegraf+InfluxDB+Grafana/gRPC/gNMI）→ Day N（运维：Guest Shell/容器/GNOI）
```

你现在学的 gRPC/gNMI 属于 Day 2 监控阶段，后续课程会继续讲 GNOI 等 Day N 维护阶段的内容。

# 4 实验环境
## 4.1 C9800路由器配置

1、C9800路由器配置
gnxi：gnmi、gnoi
```
hostname C9800
!
clock timezone GMT 8 0
!
no ip domain lookup
!
crypto pki trustpoint qytgnmi
 revocation-check none
!
username admin privilege 15 secret Cisc0123
!
interface GigabitEthernet1
 no switchport
 ip address 10.10.1.11 255.255.255.0
 no shutdown
!
ip http server
ip http authentication local
ip http secure-server
!
line vty 0 15
 exec-timeout 0 0
 login local
 transport input ssh
!
gnxi
gnxi secure-password-auth
gnxi secure-trustpoint qytgnmi
gnxi secure-server
gnxi server
netconf-yang
restconf
end
```

2、路由器手动设置时间
```
C9800#clock set 16:09:50 Oct 31 2026
```

## 4.2 下载git QYT_NGINX

```
[root@rocky-linux-1 ~]# git clone https://github.com/collinsctk/QYT_NGINX.git
Cloning into 'QYT_NGINX'...
remote: Enumerating objects: 216, done.
remote: Counting objects: 100% (216/216), done.
remote: Compressing objects: 100% (168/168), done.
remote: Total 216 (delta 111), reused 115 (delta 38), pack-reused 0 (from 0)
Receiving objects: 100% (216/216), 7.81 MiB | 10.03 MiB/s, done.
Resolving deltas: 100% (111/111), done.
```

## 4.3 产生证书P12文件

```
[root@rocky-linux-1 cfssl]# python3 auto_cert_chain.py 
请输入域名:192.168.31.14
明文证书文件到: /root/QYT_NGINX/cfssl/server.pem
明文私钥文件: /root/QYT_NGINX/cfssl/server-key.pem
PKCS12加密打包后的文件:/root/QYT_NGINX/cfssl/192.168.31.14.p12
PKCS12加密密码为:Cisc0123
[root@rocky-linux-1 cfssl]# 
```

## 4.4 产生base64编码的证书(完整证书链)`[注意:gnmi很讲究，访问的地址或者域名，要和证书的信息匹配]`

```
[root@rocky-linux-1 cfssl]# base64 192.168.31.14.p12 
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
AA==
[root@rocky-linux-1 cfssl]# 
```

## 4.5 C9800导入证书

```
C9800(config)#crypto pki import qytgnmi pkcs12 terminal password Cisc0123
Enter the base 64 encoded pkcs12.
End with a blank line or the word "quit" on a line by itself:
此处，粘贴产生base64编码的证书
```

再按2次回车
```
CRYPTO_PKI: Imported PKCS12 file successfully.
C9800(config)#
```

## 4.6 C9800查看证书

```
C9800#show crypto pki certificates
Certificate
  Status: Available
  Certificate Serial Number (hex): 4501E24F3BBCF379D7DF819ADEE922A3ECA72F5A
  Certificate Usage: General Purpose
  Issuer: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Subject:
    Name: 192.168.31.14
    IP Address: 192.168.31.14
    cn=192.168.31.14
    ou=qytangnetdevops
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Validity Date: 
    start date: 10:58:00 GMT Nov 1 2026
    end   date: 10:58:00 GMT Oct 29 2036
  Associated Trustpoints: qytgnmi 

CA Certificate
  Status: Available
  Certificate Serial Number (hex): 1881D60643A0D0263AF8830F57B823477B15161C
  Certificate Usage: Signature
  Issuer: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Subject: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Validity Date: 
    start date: 11:40:00 GMT May 13 2023
    end   date: 11:40:00 GMT May 8 2043
  Associated Trustpoints: qytgnmi 

CA Certificate
  Status: Available
  Certificate Serial Number (hex): 01
  Certificate Usage: Signature
  Issuer: 
    cn=Cisco Licensing Root CA
    o=Cisco
  Subject: 
    cn=Cisco Licensing Root CA
    o=Cisco
  Validity Date: 
    start date: 03:48:47 GMT May 31 2013
    end   date: 03:48:47 GMT May 31 2038
  Associated Trustpoints: Trustpool SLA-TrustPoint 
  Storage: nvram:CiscoLicensi#1CA.cer

Router Self-Signed Certificate
  Status: Available
  Certificate Serial Number (hex): 01
  Certificate Usage: General Purpose
  Issuer: 
    cn=IOS-Self-Signed-Certificate-3791287955
  Subject:
    Name: IOS-Self-Signed-Certificate-3791287955
    cn=IOS-Self-Signed-Certificate-3791287955
  Validity Date: 
    start date: 19:48:25 GMT Oct 31 2026
    end   date: 19:48:25 GMT Oct 30 2036
  Associated Trustpoints: TP-self-signed-3791287955 
  Storage: nvram:IOS-Self-Sig#1.cer


C9800#
```

## 4.7 查看gNMI状态

```
C9800#show gnxi state detail 
Settings
========
  Server: Enabled
  Server port: 50052
  Secure server: Enabled
  Secure server port: 9339
  Secure client authentication: Disabled
  Secure trustpoint: qytgnmi
  Secure client trustpoint: 
  Secure password authentication: Enabled

GNMI
====
  Admin state: Enabled
  Oper status: Up
  State: Provisioned

  gRPC Server
  -----------
    Admin state: Enabled
    Oper status: Up

  Configuration service
  ---------------------
    Admin state: Enabled
    Oper status: Up

  Telemetry service
  -----------------
    Admin state: Enabled
    Oper status: Up

GNOI
====

  Cert Management service
  -----------------
    Admin state: Enabled
    Oper status: Up

  OS Image service
  ----------------
    Admin state: Disabled
    Oper status: Up
    Supported: Not supported on this platform

  Factory Reset service
  ---------------------
    Admin state: Enabled
    Oper status: Up
    Supported: Not supported on this platform

gRPC Tunnel
===========
  Admin state: Enabled
  Oper status: Up


C9800#
```

## 4.8 准备 Docker Compose

```
services:
  gnmic:
    image: ghcr.io/openconfig/gnmic:0.46.0
    working_dir: /work
    volumes:
      - .:/work/gnmi
      - ../cert:/work/cert:ro
```

## 4.9 拉取 gnmic 容器镜像

本版本不在系统上直接安装 `gnmic`，只使用官方容器镜像测试 `gnmic` 命令。

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi
docker compose -f docker-compose.gnmi-basic.yml pull gnmic
```

## 4.10 查看 gnmic 版本

```
(.venv) [root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic version
[+] run 1/1
 ✔ Network gnmi_default Created                                                                                                                                                                       0.0s
Container gnmi-gnmic-run-66388148bdaa Creating 
Container gnmi-gnmic-run-66388148bdaa Created 
version : 0.46.0
 commit : 0e753af5
   date : 2026-05-14T22:18:43Z
 gitURL : https://github.com/openconfig/gnmic
   docs : https://gnmic.openconfig.net
(.venv) [root@rocky-linux-1 gnmi]# 
```

## 4.11 路由器 gnxi 配置(普通用户密码认证)

这部分是路由器上的配置，不是在容器里执行。普通用户名密码认证模式下，后续 `gnmic` 命令需要携带 `-u admin -p Cisc0123`。

执行命令:
```
gnxi
gnxi secure-password-auth
gnxi secure-trustpoint qytgnmi
gnxi secure-server
gnxi server
~~~~忽略其他输出~~~~
```

## 4.12 测试 capabilities

注意: gNMI 很讲究，访问的地址或者域名要和证书的信息匹配。

```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  capabilities
```

```
[root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  capabilities
Container gnmi-gnmic-run-3a1de6957cb0 Creating 
Container gnmi-gnmic-run-3a1de6957cb0 Created 
gNMI version: 0.7.0
supported models:
  - Cisco-IOS-XE-aaa-actions-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-aaa-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-aaa-oper, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-acl-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-app-hosting-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-app-hosting-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-arp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ios-common-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-bfd-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-bgp-actions-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-bgp-common-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-cdp-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-cellwan-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-cfm-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-chassis-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-checkpoint-archive-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-cli-preview-rpc, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-cloud-services-cfg, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-cloud-services-rpc, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-common-types, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-crypto-actions-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-crypto-oper, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-crypto-pki-events, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-crypto-pki-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-device-hardware-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-dhcp-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-dmi-common-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-dns-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-eem-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-efp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-environment-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-eogre-tunnel-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-tunnel-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ethernet-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-event-history-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-fib-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-fib-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-flow-monitor-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-gir-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-gnmi-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-gnss-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-ha-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-hsrp-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-hsrp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-install-event-types, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-install-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-install-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-install-oper-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-install-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-interfaces-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ios-events-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-utd-common-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-ip-sla-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ip-sla-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-ipv6-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-isis-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-l2tp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-l2vpn-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-linecard-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-lldp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-logging-ios-actions-rpc, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-mdt-capabilities-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mdt-common-defs, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-mdt-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-mdt-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mdt-oper-v2, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-mdt-stats-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-memory-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mlppp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mpls-forwarding-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mpls-ldp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mpls-te-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-mroute-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-msdp-oper, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-nat-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ncch-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ncch-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-netconf-diag-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-netconf-diag-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ntp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ospf-common, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-ospf-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-perf-measure-events, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-perf-measure-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-pim-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-platform-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-platform-software-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-platform-software-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-ppp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-process-cpu-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-process-memory-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-qfp-classification-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-qfp-crypto-dp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-qfp-resource-utilization-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-qfp-stats-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-sm-enum-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-sm-events-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-stack-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-system-integrity-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-tech-support-events, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-tech-support-rpc, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-trace-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-trace-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-transceiver-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-trustsec-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-tunnel-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-umbrella-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-utd-actions-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-utd-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-vlan-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-vrf-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-vrrp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-vrrp-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-access-point-cfg-rpc, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-enum-types, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-types, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-access-point-cmd-rpc, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-access-point-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-ap-types, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-actions-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-afc-cloud-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-afc-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-afc-types, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-ap-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-ap-global-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-apf-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-awips-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-ble-ltx-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-wireless-ble-mgmt-cmd-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-ble-mgmt-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-client-global-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-client-types, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-client-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-mobility-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-client-rpc, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-cts-sxp-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-cts-sxp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-dot11-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-dot15-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-events-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wsa-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-fabric-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-flex-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-fqdn-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-general-cfg, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-general-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-geolocation-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-geolocation-types, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-hotspot-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-hyperlocation-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-lisp-agent-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-location-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-location-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-rrm-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-mcast-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-mdns-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-mesh-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-mesh-global-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-mesh-oper, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-mesh-rpc, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-mobility-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-mobility-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-wireless-mstream-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-nmsp-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-power-cfg, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-radio-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-rf-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-rfid-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-rfid-global-oper, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-rfid-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-wireless-rlan-cfg, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-rogue-cfg, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-rogue-types, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-rogue-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-rrm-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-rrm-emul-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-wireless-rrm-global-oper, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-rrm-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-rrm-rpc, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-wireless-rule-cfg, Cisco Systems, Inc., 2023-07-01
  - Cisco-IOS-XE-wireless-rule-mdns-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-sdavc-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-security-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-sisf-global-oper, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-site-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-tunnel-cfg, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-tunnel-types, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-wireless-tunnel-oper, Cisco Systems, Inc., 2023-11-01
  - Cisco-IOS-XE-wireless-wlan-cfg, Cisco Systems, Inc., 2024-03-01
  - Cisco-IOS-XE-wireless-wlan-global-oper, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-xcopy-events, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-xcopy-rpc, Cisco Systems, Inc., 2022-11-01
  - Cisco-IOS-XE-yang-interfaces-cfg, Cisco Systems, Inc., 2023-03-01
  - Cisco-IOS-XE-yang-interfaces-oper, Cisco Systems, Inc., 2023-07-01
  - ietf-interfaces, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 2014-05-08
  - cisco-xe-ietf-ip-deviation, Cisco Systems, Inc., 2016-08-10
  - cisco-xe-ietf-ipv4-unicast-routing-deviation, Cisco Systems, Inc., 2015-09-11
  - cisco-xe-ietf-ipv6-unicast-routing-deviation, Cisco Systems, Inc., 2015-09-11
  - cisco-xe-ietf-ospf-deviation, Cisco Systems, Inc., 2018-02-09
  - cisco-xe-ietf-routing-deviation, Cisco Systems, Inc., 2016-07-09
  - cisco-xe-ietf-routing-ext, Cisco Systems, Inc., 2024-03-01
  - cisco-xe-openconfig-access-points-deviation, Cisco Systems, Inc., 2020-03-01
  - cisco-xe-openconfig-acl-deviation, Cisco Systems, Inc., 2017-08-25
  - cisco-xe-openconfig-acl-ext, Cisco, 1.0.2
  - cisco-xe-openconfig-aft-deviation, Cisco Systems, Inc., 2018-12-05
  - cisco-xe-openconfig-bgp-deviation, Cisco Systems, Inc., 2024-03-01
  - cisco-xe-openconfig-bgp-policy-deviation, Cisco Systems, Inc., 2017-07-24
  - cisco-xe-openconfig-evpn-deviation, Cisco Systems, Inc., 2023-11-01
  - cisco-xe-openconfig-if-ethernet-ext, Cisco Systems, Inc., 2017-10-30
  - cisco-xe-openconfig-if-ip-deviation, Cisco Systems, Inc., 2017-03-04
  - cisco-xe-openconfig-interfaces-deviation, Cisco Systems, Inc., 2018-08-21
  - cisco-xe-openconfig-interfaces-ext, Cisco Systems, Inc., 2018-07-14
  - cisco-xe-openconfig-isis-deviation, Cisco Systems, Inc., 2018-12-05
  - cisco-xe-openconfig-isis-policy-deviation, Cisco Systems, Inc., 2020-07-30
  - cisco-xe-openconfig-lldp-deviation, Cisco Systems, Inc., 2018-07-25
  - cisco-xe-openconfig-local-routing-deviation, Cisco Systems, Inc., 2020-09-20
  - cisco-xe-openconfig-mpls-deviation, Cisco Systems, Inc., 2019-06-27
  - cisco-xe-openconfig-network-instance-deviation, Cisco Systems, Inc., 2023-10-13
  - cisco-xe-openconfig-network-instance-l2-deviation, Cisco Systems, Inc., 2023-11-01
  - cisco-xe-openconfig-rib-bgp-ext, Cisco Systems, Inc., 2016-11-30
  - openconfig-bgp-types, OpenConfig working group, 5.3.1
  - cisco-xe-openconfig-routing-policy-deviation, Cisco Systems, Inc., 2017-03-30
  - cisco-xe-openconfig-segment-routing-deviation, Cisco Systems, Inc., 2018-12-05
  - cisco-xe-openconfig-system-ext, Cisco, 1.0.2
  - cisco-xe-openconfig-system-grpc-deviation, Cisco Systems, Inc., 2021-10-22
  - cisco-xe-openconfig-vlan-ext, Cisco Systems, 2017-06-14
  - cisco-xe-wireless-openconfig-if-ethernet-deviation, Cisco Systems, Inc., 2021-07-01
  - cisco-xe-wireless-openconfig-vlan-deviation, Cisco Systems, 2019-04-24
  - openconfig-inet-types, OpenConfig working group, 0.3.1
  - iana-if-type, IANA, 2014-05-08
  - ietf-diffserv-action, IETF NETMOD (Netmod Working Group) Working Group, 2015-04-07
  - ietf-diffserv-classifier, IETF NETMOD (Netmod Working Group) Working Group, 2015-04-07
  - ietf-diffserv-policy, IETF NETMOD (Netmod Working Group) Working Group, 2015-04-07
  - ietf-diffserv-target, IETF NETMOD (Netmod Working Group) Working Group, 2015-04-07
  - ietf-ipv6-unicast-routing, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 2015-05-25
  - ietf-ip, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 2014-06-16
  - ietf-interfaces-ext, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 
  - ietf-ipv4-unicast-routing, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 2015-05-25
  - ietf-key-chain, Cisco Systems
170 West Tasman Drive
San Jose, CA 95134-1706
USA, 2015-02-24
  - ietf-netconf-acm, IETF NETCONF (Network Configuration) Working Group, 2012-02-22
  - ietf-ospf, Cisco Systems
170 West Tasman Drive
San Jose, CA 95134-1706
USA, 2015-03-09
  - ietf-routing, IETF NETMOD (NETCONF Data Modeling Language) Working Group, 2015-05-25
  - openconfig-policy-types, OpenConfig working group, 2.0.1
  - openconfig-aaa, OpenConfig working group, 0.5.0
  - openconfig-aaa-types, OpenConfig working group, 0.4.1
  - openconfig-access-points, OpenConfig working group, 0.2.0
  - openconfig-wifi-types, OpenConfig working group, 0.1.0
  - openconfig-vlan-types, OpenConfig working group, 1.0.2
  - openconfig-system-logging, OpenConfig working group, 0.3.0
  - openconfig-types, OpenConfig working group, 0.6.0
  - openconfig-yang-types, OpenConfig working group, 0.2.1
  - openconfig-acl, OpenConfig working group, 1.0.0
  - openconfig-interfaces, OpenConfig working group, 2.3.0
  - openconfig-packet-match-types, OpenConfig working group, 1.0.0
  - openconfig-aft, OpenConfig working group, 2.2.0
  - openconfig-aft-network-instance, OpenConfig working group, 0.3.1
  - openconfig-aft-types, OpenConfig Working Group, 1.1.0
  - openconfig-alarm-types, OpenConfig working group, 0.2.1
  - openconfig-alarms, OpenConfig working group, 0.1.0
  - openconfig-ap-manager, OpenConfig working group, 0.1.0
  - openconfig-bfd, OpenConfig working group, 0.2.2
  - openconfig-bgp, OpenConfig working group, 9.1.0
  - openconfig-bgp-policy, OpenConfig working group, 6.1.0
  - openconfig-evpn, OpenConfig working group, 0.5.0
  - openconfig-evpn-types, OpenConfig working group, 0.2.0
  - openconfig-extensions, OpenConfig working group, 2020-06-16
  - openconfig-if-aggregate, OpenConfig working group, 2.3.0
  - openconfig-if-ethernet, OpenConfig working group, 2.8.1
  - openconfig-if-ip, OpenConfig working group, 2.3.0
  - openconfig-if-ip-ext, OpenConfig working group, 2.3.0
  - openconfig-if-types, OpenConfig working group, 0.2.1
  - openconfig-igmp, OpenConfig working group, 0.2.0
  - openconfig-igmp-types, OpenConfig working group, 0.1.1
  - openconfig-vlan, OpenConfig working group, 1.0.2
  - openconfig-isis, OpenConfig working group, 0.2.1
  - openconfig-isis-lsdb-types, OpenConfig working group, 0.2.1
  - openconfig-isis-policy, OpenConfig working group, 0.2.1
  - openconfig-isis-types, OpenConfig working group, 0.2.1
  - openconfig-keychain, OpenConfig working group, 0.4.0
  - openconfig-keychain-types, OpenConfig working group, 0.2.0
  - openconfig-license, OpenConfig working group, 0.2.0
  - openconfig-lldp, OpenConfig working group, 0.2.1
  - openconfig-lldp-types, OpenConfig working group, 0.1.0
  - openconfig-local-routing, OpenConfig working group, 1.0.0
  - openconfig-messages, OpenConfig working group, 0.0.1
  - openconfig-mpls, OpenConfig working group, 2.1.0
  - openconfig-mpls-ldp, OpenConfig working group, 2.1.0
  - openconfig-mpls-rsvp, OpenConfig working group, 2.1.0
  - openconfig-mpls-sr, OpenConfig working group, 2.1.0
  - openconfig-mpls-types, OpenConfig working group, 3.4.0
  - openconfig-network-instance, OpenConfig working group, 4.0.2
  - openconfig-programming-errors, OpenConfig working group, 0.1.0
  - openconfig-pcep, OpenConfig working group, 0.1.1
  - openconfig-pim-types, OpenConfig working group, 0.1.1
  - openconfig-ospf-types, OpenConfig working group, 0.1.3
  - openconfig-routing-policy, OpenConfig working group, 2.0.1
  - openconfig-network-instance-types, OpenConfig working group, 0.9.1
  - openconfig-network-instance-l3, OpenConfig working group, 2.0.0
  - openconfig-network-instance-policy, OpenConfig working group, 0.1.1
  - openconfig-ospf-policy, OpenConfig working group, 0.1.3
  - openconfig-ospfv2, OpenConfig working group, 0.2.3
  - openconfig-packet-match, OpenConfig working group, 1.0.0
  - openconfig-pim, OpenConfig working group, 0.4.1
  - openconfig-platform, OpenConfig working group, 0.12.1
  - openconfig-platform-cpu, OpenConfig working group, 0.1.1
  - openconfig-platform-types, OpenConfig working group, 0.10.1
  - openconfig-policy-forwarding, OpenConfig working group, 0.3.0
  - openconfig-procmon, OpenConfig working group, 0.3.0
  - openconfig-rib-bgp, OpenConfig working group, 0.8.1
  - openconfig-rib-bgp-ext, OpenConfig working group, 0.6.0
  - openconfig-rib-bgp-types, OpenConfig working group, 0.5.0
  - openconfig-route-summary, OpenConfig working group, 1.0.0
  - openconfig-segment-routing, OpenConfig working group, 0.0.3
  - openconfig-segment-routing-types, OpenConfig working group, 0.2.0
  - openconfig-system, OpenConfig working group, 0.10.1
  - openconfig-system-grpc, OpenConfig working group, 0.1.1
  - openconfig-system-terminal, OpenConfig working group, 0.3.0
  - openconfig-wifi-mac, OpenConfig working group, 0.3.0
  - openconfig-wifi-phy, OpenConfig working group, 0.2.0
supported encodings:
  - JSON
  - JSON_IETF
  - PROTO

[root@rocky-linux-1 gnmi]# 
```

## 4.13 路由器配置（激活 mTLS）

此处是客户端证书和私钥。可选。

注意: 这是最终配置，需要清除一些之前的 `gnxi` 配置。只是刷下面的配置不行，需要去掉 `gnxi secure-password-auth`，也就是执行 `no gnxi secure-password-auth`。
这部分是路由器上的配置，不是在容器里执行。mTLS 模式下，后续 `gnmic` 命令不需要用户名密码，而是使用客户端证书和私钥。
执行命令:
```
no gnxi secure-password-auth
gnxi
gnxi secure-client-auth
gnxi secure-peer-verify-trustpoint qytgnmi
gnxi secure-trustpoint qytgnmi
gnxi secure-server
gnxi server
```

## 4.14 gnmic 使用 mTLS 访问

此处是客户端证书和私钥。可选。

如果路由器已经切换到 mTLS 配置，可以使用下面的容器命令。
执行命令:
```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  --tls-ca ./cert/ca.cer \
  --tls-cert ./cert/gnmiclient.pem \
  --tls-key ./cert/gnmiclient-key.pem \
  capabilities
```
当前实测设备处于普通用户名密码认证模式，直接运行 mTLS 命令时返回如下。
执行结果:
```
target "10.10.1.11:9339", capabilities request failed: "10.10.1.11:9339" CapabilitiesRequest failed: rpc error: code = Unauthenticated desc = Cannot find the username
Error: one or more requests failed
```

## 4.15 get 接口信息

如果前面已经把路由器切换到 mTLS 模式，而这里要恢复到普通用户名密码认证，需要先在路由器上执行下面的配置切换。
执行命令:
```
no gnxi secure-peer-verify-trustpoint qytgnmi
no gnxi secure-client-auth
gnxi secure-password-auth
```

然后再使用容器版 `gnmic` 执行 get 测试。
执行命令:
```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  get --path openconfig:/interfaces
```
执行结果:
```
[root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  get --path openconfig:/interfaces
Container gnmi-gnmic-run-a721458d8b23 Creating 
Container gnmi-gnmic-run-a721458d8b23 Created 
[
  {
    "source": "192.168.31.14:9339",
    "timestamp": 1793533088528653446,
    "time": "2026-11-01T11:38:08.528653446Z",
    "updates": [
      {
        "Path": "openconfig:/interfaces",
        "values": {
          "interfaces": {
            "interface": [
              {
                "config": {
                  "enabled": true,
                  "name": "GigabitEthernet1",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "name": "GigabitEthernet1",
                "openconfig-if-ethernet:ethernet": {
                  "config": {
                    "auto-negotiate": true,
                    "cisco-xe-openconfig-if-ethernet-ext:switchport": false,
                    "enable-flow-control": true,
                    "mac-address": "00:0c:29:c2:20:81"
                  },
                  "state": {
                    "auto-negotiate": true,
                    "cisco-xe-openconfig-if-ethernet-ext:switchport": false,
                    "counters": {
                      "in-8021q-frames": "0",
                      "in-crc-errors": "0",
                      "in-fragment-frames": "0",
                      "in-jabber-frames": "0",
                      "in-mac-control-frames": "0",
                      "in-mac-pause-frames": "0",
                      "in-oversize-frames": "0",
                      "out-8021q-frames": "0",
                      "out-mac-control-frames": "0",
                      "out-mac-pause-frames": "0"
                    },
                    "enable-flow-control": false,
                    "hw-mac-address": "00:0c:29:c2:20:81",
                    "mac-address": "00:0c:29:c2:20:81",
                    "negotiated-duplex-mode": "FULL",
                    "negotiated-port-speed": "SPEED_1GB",
                    "port-speed": "SPEED_1GB"
                  }
                },
                "state": {
                  "admin-status": "UP",
                  "counters": {
                    "in-broadcast-pkts": "0",
                    "in-discards": "0",
                    "in-errors": "0",
                    "in-fcs-errors": "0",
                    "in-multicast-pkts": "0",
                    "in-octets": "378925406",
                    "in-unicast-pkts": "471824",
                    "in-unknown-protos": "0",
                    "last-clear": "1793530623000000000",
                    "out-broadcast-pkts": "0",
                    "out-discards": "0",
                    "out-errors": "0",
                    "out-multicast-pkts": "0",
                    "out-octets": "637124",
                    "out-unicast-pkts": "6587"
                  },
                  "enabled": true,
                  "ifindex": 1,
                  "last-change": "1793530841343000000",
                  "name": "GigabitEthernet1",
                  "oper-status": "UP",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "subinterfaces": {
                  "subinterface": [
                    {
                      "config": {
                        "enabled": true,
                        "index": 0
                      },
                      "index": 0,
                      "openconfig-if-ip:ipv4": {
                        "addresses": {
                          "address": [
                            {
                              "config": {
                                "ip": "192.168.31.14",
                                "prefix-length": 24
                              },
                              "ip": "192.168.31.14",
                              "state": {
                                "ip": "192.168.31.14",
                                "prefix-length": 24
                              }
                            }
                          ]
                        },
                        "proxy-arp": {
                          "config": {
                            "mode": "ALL"
                          },
                          "state": {
                            "mode": "ALL"
                          }
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "337462",
                            "in-pkts": "3903",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "6415",
                            "out-octets": "607814",
                            "out-pkts": "6415"
                          }
                        }
                      },
                      "openconfig-if-ip:ipv6": {
                        "config": {
                          "enabled": false
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "0",
                            "in-pkts": "0",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "0",
                            "out-octets": "0",
                            "out-pkts": "0"
                          },
                          "enabled": false
                        }
                      },
                      "state": {
                        "admin-status": "UP",
                        "counters": {
                          "in-broadcast-pkts": "0",
                          "in-discards": "0",
                          "in-errors": "0",
                          "in-fcs-errors": "0",
                          "in-multicast-pkts": "0",
                          "in-octets": "378925406",
                          "in-unicast-pkts": "471824",
                          "in-unknown-protos": "0",
                          "last-clear": "1793530623000000000",
                          "out-broadcast-pkts": "0",
                          "out-discards": "0",
                          "out-errors": "0",
                          "out-multicast-pkts": "0",
                          "out-octets": "637124",
                          "out-unicast-pkts": "6587"
                        },
                        "enabled": true,
                        "ifindex": 1,
                        "last-change": "1793530841343000000",
                        "name": "GigabitEthernet1",
                        "oper-status": "UP"
                      }
                    }
                  ]
                }
              },
              {
                "config": {
                  "enabled": true,
                  "name": "GigabitEthernet2",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "name": "GigabitEthernet2",
                "openconfig-if-ethernet:ethernet": {
                  "config": {
                    "auto-negotiate": true,
                    "enable-flow-control": true,
                    "mac-address": "00:0c:29:c2:20:8b"
                  },
                  "state": {
                    "auto-negotiate": true,
                    "counters": {
                      "in-8021q-frames": "0",
                      "in-crc-errors": "0",
                      "in-fragment-frames": "0",
                      "in-jabber-frames": "0",
                      "in-mac-control-frames": "0",
                      "in-mac-pause-frames": "0",
                      "in-oversize-frames": "0",
                      "out-8021q-frames": "0",
                      "out-mac-control-frames": "0",
                      "out-mac-pause-frames": "0"
                    },
                    "enable-flow-control": false,
                    "hw-mac-address": "00:0c:29:c2:20:8b",
                    "mac-address": "00:0c:29:c2:20:8b",
                    "negotiated-duplex-mode": "FULL",
                    "negotiated-port-speed": "SPEED_1GB",
                    "port-speed": "SPEED_1GB"
                  }
                },
                "state": {
                  "admin-status": "UP",
                  "counters": {
                    "in-broadcast-pkts": "0",
                    "in-discards": "0",
                    "in-errors": "0",
                    "in-fcs-errors": "0",
                    "in-multicast-pkts": "0",
                    "in-octets": "373803692",
                    "in-unicast-pkts": "472844",
                    "in-unknown-protos": "0",
                    "last-clear": "1793530624000000000",
                    "out-broadcast-pkts": "0",
                    "out-discards": "0",
                    "out-errors": "0",
                    "out-multicast-pkts": "0",
                    "out-octets": "34443",
                    "out-unicast-pkts": "215"
                  },
                  "enabled": true,
                  "ifindex": 2,
                  "last-change": "1793530842365000000",
                  "name": "GigabitEthernet2",
                  "oper-status": "UP",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "subinterfaces": {
                  "subinterface": [
                    {
                      "config": {
                        "enabled": true,
                        "index": 0
                      },
                      "index": 0,
                      "openconfig-if-ip:ipv4": {
                        "proxy-arp": {
                          "config": {
                            "mode": "ALL"
                          },
                          "state": {
                            "mode": "ALL"
                          }
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "0",
                            "in-pkts": "0",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "0",
                            "out-octets": "0",
                            "out-pkts": "0"
                          }
                        }
                      },
                      "openconfig-if-ip:ipv6": {
                        "config": {
                          "enabled": false
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "0",
                            "in-pkts": "0",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "0",
                            "out-octets": "0",
                            "out-pkts": "0"
                          },
                          "enabled": false
                        }
                      },
                      "state": {
                        "admin-status": "UP",
                        "counters": {
                          "in-broadcast-pkts": "0",
                          "in-discards": "0",
                          "in-errors": "0",
                          "in-fcs-errors": "0",
                          "in-multicast-pkts": "0",
                          "in-octets": "373803692",
                          "in-unicast-pkts": "472844",
                          "in-unknown-protos": "0",
                          "last-clear": "1793530624000000000",
                          "out-broadcast-pkts": "0",
                          "out-discards": "0",
                          "out-errors": "0",
                          "out-multicast-pkts": "0",
                          "out-octets": "34443",
                          "out-unicast-pkts": "215"
                        },
                        "enabled": true,
                        "ifindex": 2,
                        "last-change": "1793530842365000000",
                        "name": "GigabitEthernet2",
                        "oper-status": "UP"
                      }
                    }
                  ]
                }
              },
              {
                "config": {
                  "enabled": true,
                  "name": "GigabitEthernet3",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "name": "GigabitEthernet3",
                "openconfig-if-ethernet:ethernet": {
                  "config": {
                    "auto-negotiate": true,
                    "enable-flow-control": true,
                    "mac-address": "00:0c:29:c2:20:95"
                  },
                  "state": {
                    "auto-negotiate": true,
                    "counters": {
                      "in-8021q-frames": "0",
                      "in-crc-errors": "0",
                      "in-fragment-frames": "0",
                      "in-jabber-frames": "0",
                      "in-mac-control-frames": "0",
                      "in-mac-pause-frames": "0",
                      "in-oversize-frames": "0",
                      "out-8021q-frames": "0",
                      "out-mac-control-frames": "0",
                      "out-mac-pause-frames": "0"
                    },
                    "enable-flow-control": false,
                    "hw-mac-address": "00:0c:29:c2:20:95",
                    "mac-address": "00:0c:29:c2:20:95",
                    "negotiated-duplex-mode": "FULL",
                    "negotiated-port-speed": "SPEED_1GB",
                    "port-speed": "SPEED_1GB"
                  }
                },
                "state": {
                  "admin-status": "UP",
                  "counters": {
                    "in-broadcast-pkts": "0",
                    "in-discards": "0",
                    "in-errors": "0",
                    "in-fcs-errors": "0",
                    "in-multicast-pkts": "0",
                    "in-octets": "372549924",
                    "in-unicast-pkts": "471665",
                    "in-unknown-protos": "0",
                    "last-clear": "1793530623000000000",
                    "out-broadcast-pkts": "0",
                    "out-discards": "0",
                    "out-errors": "0",
                    "out-multicast-pkts": "0",
                    "out-octets": "34866",
                    "out-unicast-pkts": "216"
                  },
                  "enabled": true,
                  "ifindex": 3,
                  "last-change": "1793530841367000000",
                  "name": "GigabitEthernet3",
                  "oper-status": "UP",
                  "type": "iana-if-type:ethernetCsmacd"
                },
                "subinterfaces": {
                  "subinterface": [
                    {
                      "config": {
                        "enabled": true,
                        "index": 0
                      },
                      "index": 0,
                      "openconfig-if-ip:ipv4": {
                        "proxy-arp": {
                          "config": {
                            "mode": "ALL"
                          },
                          "state": {
                            "mode": "ALL"
                          }
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "0",
                            "in-pkts": "0",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "0",
                            "out-octets": "0",
                            "out-pkts": "0"
                          }
                        }
                      },
                      "openconfig-if-ip:ipv6": {
                        "config": {
                          "enabled": false
                        },
                        "state": {
                          "counters": {
                            "in-discarded-pkts": "0",
                            "in-error-pkts": "0",
                            "in-forwarded-octets": "0",
                            "in-forwarded-pkts": "0",
                            "in-octets": "0",
                            "in-pkts": "0",
                            "out-discarded-pkts": "0",
                            "out-error-pkts": "0",
                            "out-forwarded-octets": "0",
                            "out-forwarded-pkts": "0",
                            "out-octets": "0",
                            "out-pkts": "0"
                          },
                          "enabled": false
                        }
                      },
                      "state": {
                        "admin-status": "UP",
                        "counters": {
                          "in-broadcast-pkts": "0",
                          "in-discards": "0",
                          "in-errors": "0",
                          "in-fcs-errors": "0",
                          "in-multicast-pkts": "0",
                          "in-octets": "372549924",
                          "in-unicast-pkts": "471665",
                          "in-unknown-protos": "0",
                          "last-clear": "1793530623000000000",
                          "out-broadcast-pkts": "0",
                          "out-discards": "0",
                          "out-errors": "0",
                          "out-multicast-pkts": "0",
                          "out-octets": "34866",
                          "out-unicast-pkts": "216"
                        },
                        "enabled": true,
                        "ifindex": 3,
                        "last-change": "1793530841367000000",
                        "name": "GigabitEthernet3",
                        "oper-status": "UP"
                      }
                    }
                  ]
                }
              },
              {
                "config": {
                  "enabled": false,
                  "name": "Vlan1",
                  "type": "iana-if-type:l3ipvlan"
                },
                "name": "Vlan1",
                "openconfig-vlan:routed-vlan": {
                  "openconfig-if-ip:ipv4": {
                    "state": {
                      "counters": {
                        "in-discarded-pkts": "0",
                        "in-error-pkts": "0",
                        "in-forwarded-octets": "0",
                        "in-forwarded-pkts": "0",
                        "in-octets": "0",
                        "in-pkts": "0",
                        "out-discarded-pkts": "0",
                        "out-error-pkts": "0",
                        "out-forwarded-octets": "0",
                        "out-forwarded-pkts": "0",
                        "out-octets": "0",
                        "out-pkts": "0"
                      }
                    }
                  },
                  "openconfig-if-ip:ipv6": {
                    "config": {
                      "enabled": false
                    },
                    "state": {
                      "counters": {
                        "in-discarded-pkts": "0",
                        "in-error-pkts": "0",
                        "in-forwarded-octets": "0",
                        "in-forwarded-pkts": "0",
                        "in-octets": "0",
                        "in-pkts": "0",
                        "out-discarded-pkts": "0",
                        "out-error-pkts": "0",
                        "out-forwarded-octets": "0",
                        "out-forwarded-pkts": "0",
                        "out-octets": "0",
                        "out-pkts": "0"
                      },
                      "enabled": false
                    }
                  }
                },
                "state": {
                  "admin-status": "DOWN",
                  "counters": {
                    "in-broadcast-pkts": "0",
                    "in-discards": "0",
                    "in-errors": "0",
                    "in-fcs-errors": "0",
                    "in-multicast-pkts": "0",
                    "in-octets": "0",
                    "in-unicast-pkts": "0",
                    "in-unknown-protos": "0",
                    "last-clear": "1793530623000000000",
                    "out-broadcast-pkts": "0",
                    "out-discards": "0",
                    "out-errors": "0",
                    "out-multicast-pkts": "0",
                    "out-octets": "0",
                    "out-unicast-pkts": "0"
                  },
                  "enabled": false,
                  "ifindex": 6,
                  "last-change": "1793530834612000000",
                  "name": "Vlan1",
                  "oper-status": "DOWN",
                  "type": "iana-if-type:l3ipvlan"
                }
              }
            ]
          }
        }
      }
    ]
  }
]
[root@rocky-linux-1 gnmi]# 
```

## 4.16 set 接口描述

执行命令:
```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  set --update-path 'interfaces/interface[name=GigabitEthernet1]/config/description' \
  --update-value 'qytang gnmi test'
```
执行结果:
```
[root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  set --update-path 'interfaces/interface[name=GigabitEthernet1]/config/description' \
  --update-value 'qytang gnmi test'
Container gnmi-gnmic-run-6efca66a723d Creating 
Container gnmi-gnmic-run-6efca66a723d Created 
{
  "source": "192.168.31.14:9339",
  "timestamp": 1793533328960668087,
  "time": "2026-11-01T11:42:08.960668087Z",
  "results": [
    {
      "operation": "UPDATE",
      "path": "interfaces/interface[name=GigabitEthernet1]/config/description"
    }
  ]
}
[root@rocky-linux-1 gnmi]# 
```

```
C9800#show run interface g 1
Building configuration...

Current configuration : 137 bytes
!
interface GigabitEthernet1
 description qytang gnmi test
 no switchport
 ip address 192.168.31.14 255.255.255.0
 negotiation auto
end

C9800#
```

## 4.17 删除接口描述

执行命令:
```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  set --delete 'interfaces/interface[name=GigabitEthernet1]/config/description'
```
执行结果:
```
[root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  set --delete 'interfaces/interface[name=GigabitEthernet1]/config/description'
Container gnmi-gnmic-run-8c1547ae2765 Creating 
Container gnmi-gnmic-run-8c1547ae2765 Created 
{
  "source": "192.168.31.14:9339",
  "timestamp": 1793533544915272753,
  "time": "2026-11-01T11:45:44.915272753Z",
  "results": [
    {
      "operation": "DELETE",
      "path": "interfaces/interface[name=GigabitEthernet1]/config/description"
    }
  ]
}
[root@rocky-linux-1 gnmi]# 
```

```
C9800#show run interface g 1
Building configuration...

Current configuration : 107 bytes
!
interface GigabitEthernet1
 no switchport
 ip address 192.168.31.14 255.255.255.0
 negotiation auto
end

C9800#
```

## 4.18 订阅接口信息

订阅命令会持续运行，测试时可以用 Ctrl+C 结束。

执行命令:
```
docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  subscribe --path "/interfaces/interface/state/counters" \
  --stream-mode sample \
  --sample-interval 1s
```
执行结果:
```
[root@rocky-linux-1 gnmi]# docker compose -f docker-compose.gnmi-basic.yml run --rm gnmic \
  -a 192.168.31.14:9339 \
  -u admin \
  -p Cisc0123 \
  --tls-ca ./cert/ca.cer \
  subscribe --path "/interfaces/interface/state/counters" \
  --stream-mode sample \
  --sample-interval 1s
Container gnmi-gnmic-run-19edca8090f2 Creating 
Container gnmi-gnmic-run-19edca8090f2 Created 
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533720933985000,
  "time": "2026-11-01T11:48:40.933985Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399705964",
          "in-unicast-pkts": "522773",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "682303",
          "out-unicast-pkts": "6793"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394607693",
          "in-unicast-pkts": "523838",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393353925",
          "in-unicast-pkts": "522659",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533720940033000,
  "time": "2026-11-01T11:48:40.940033Z"
}
{
  "sync-response": true
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533721918876000,
  "time": "2026-11-01T11:48:41.918876Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399705964",
          "in-unicast-pkts": "522773",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "682303",
          "out-unicast-pkts": "6793"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394607693",
          "in-unicast-pkts": "523838",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393353925",
          "in-unicast-pkts": "522659",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533722936320000,
  "time": "2026-11-01T11:48:42.93632Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399705964",
          "in-unicast-pkts": "522773",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "682303",
          "out-unicast-pkts": "6793"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394607693",
          "in-unicast-pkts": "523838",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393353925",
          "in-unicast-pkts": "522659",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533723913219000,
  "time": "2026-11-01T11:48:43.913219Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399705964",
          "in-unicast-pkts": "522773",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "682303",
          "out-unicast-pkts": "6793"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394607693",
          "in-unicast-pkts": "523838",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393353925",
          "in-unicast-pkts": "522659",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533724936133000,
  "time": "2026-11-01T11:48:44.936133Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399912904",
          "in-unicast-pkts": "523174",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "689715",
          "out-unicast-pkts": "6814"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394822129",
          "in-unicast-pkts": "524260",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393568361",
          "in-unicast-pkts": "523081",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}


{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533725917814000,
  "time": "2026-11-01T11:48:45.917814Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399912904",
          "in-unicast-pkts": "523174",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "689715",
          "out-unicast-pkts": "6814"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394822129",
          "in-unicast-pkts": "524260",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393568361",
          "in-unicast-pkts": "523081",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}

{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533726934075000,
  "time": "2026-11-01T11:48:46.934075Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399912904",
          "in-unicast-pkts": "523174",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "689715",
          "out-unicast-pkts": "6814"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394822129",
          "in-unicast-pkts": "524260",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393568361",
          "in-unicast-pkts": "523081",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533727943669000,
  "time": "2026-11-01T11:48:47.943669Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399912904",
          "in-unicast-pkts": "523174",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "689715",
          "out-unicast-pkts": "6814"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394822129",
          "in-unicast-pkts": "524260",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393568361",
          "in-unicast-pkts": "523081",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533728926031000,
  "time": "2026-11-01T11:48:48.926031Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "399912904",
          "in-unicast-pkts": "523174",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "689715",
          "out-unicast-pkts": "6814"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394822129",
          "in-unicast-pkts": "524260",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393568361",
          "in-unicast-pkts": "523081",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533729924549000,
  "time": "2026-11-01T11:48:49.924549Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "400078661",
          "in-unicast-pkts": "523514",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "700019",
          "out-unicast-pkts": "6830"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394998254",
          "in-unicast-pkts": "524616",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393744486",
          "in-unicast-pkts": "523437",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
{
  "source": "192.168.31.14:9339",
  "subscription-name": "default-1793504922",
  "timestamp": 1793533730919958000,
  "time": "2026-11-01T11:48:50.919958Z",
  "updates": [
    {
      "Path": "interfaces/interface[name=GigabitEthernet1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "400078661",
          "in-unicast-pkts": "523514",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "700019",
          "out-unicast-pkts": "6830"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet2]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "394998254",
          "in-unicast-pkts": "524616",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "42669",
          "out-unicast-pkts": "269"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=GigabitEthernet3]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "393744486",
          "in-unicast-pkts": "523437",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "43092",
          "out-unicast-pkts": "270"
        }
      }
    },
    {
      "Path": "interfaces/interface[name=Vlan1]/state/counters",
      "values": {
        "interfaces/interface/state/counters": {
          "in-broadcast-pkts": "0",
          "in-discards": "0",
          "in-errors": "0",
          "in-fcs-errors": "0",
          "in-multicast-pkts": "0",
          "in-octets": "0",
          "in-unicast-pkts": "0",
          "in-unknown-protos": "0",
          "last-clear": "1793530623000000000",
          "out-broadcast-pkts": "0",
          "out-discards": "0",
          "out-errors": "0",
          "out-multicast-pkts": "0",
          "out-octets": "0",
          "out-unicast-pkts": "0"
        }
      }
    }
  ]
}
^C
received signal 'interrupt'. terminating...
[root@rocky-linux-1 gnmi]# 
```

## 4.19 Python 代码运行方式（python实现上述gnmic（gnmi客户端）功能）

Python 代码不放进容器里运行，直接在系统上创建 Python 虚拟环境并安装模块即可。

需要安装的 Python 模块如下。

```
pygnmi==0.8.15
```

## 4.20 创建 Python 虚拟环境

执行命令:
```
(.venv) [root@rocky-linux-1 gnmi]# 
(.venv) [root@rocky-linux-1 gnmi]# cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi
(.venv) [root@rocky-linux-1 gnmi]# 
(.venv) [root@rocky-linux-1 gnmi]# pip install pygnmi==0.8.15
Requirement already satisfied: pygnmi==0.8.15 in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (0.8.15)
Requirement already satisfied: grpcio in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from pygnmi==0.8.15) (1.84.1)
Requirement already satisfied: protobuf in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from pygnmi==0.8.15) (7.36.2)
Requirement already satisfied: cryptography in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from pygnmi==0.8.15) (44.0.2)
Requirement already satisfied: dictdiffer in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from pygnmi==0.8.15) (0.10.0)
Requirement already satisfied: cffi>=1.12 in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from cryptography->pygnmi==0.8.15) (1.17.1)
Requirement already satisfied: pycparser in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from cffi>=1.12->cryptography->pygnmi==0.8.15) (2.22)
Requirement already satisfied: typing-extensions~=4.12 in /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages (from grpcio->pygnmi==0.8.15) (4.16.0)
(.venv) [root@rocky-linux-1 gnmi]# 
```
验证模块:
```
(.venv) [root@rocky-linux-1 gnmi]# python -c 'import pygnmi; print("pygnmi import ok")'
```
执行结果:
```
(.venv) [root@rocky-linux-1 gnmi]# python -c 'import pygnmi; print("pygnmi import ok")'
pygnmi import ok
(.venv) [root@rocky-linux-1 gnmi]# 
```

### 4.20.1 gnmi_1_get.py

gnmi_1_get.py
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient
import ssl
from pprint import pprint


def gnmi_get(address, port, ca_cert, client_cert, client_key, username, password, path):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context) as gc:
        # 发送Get请求
        get_paths = [path]
        response = gc.get(path=get_paths, encoding='JSON_IETF')
        return response


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    # path = "openconfig:/interfaces"
    # path = "openconfig:/interfaces/interface[name=GigabitEthernet1]/state"
    # path = "openconfig:/interfaces/interface[name=GigabitEthernet1]/subinterfaces/subinterface[index=0]/ipv4"
    # path = "openconfig:/interfaces/interface/state/counters"
    # path = "rfc7951:/cpu-usage/cpu-utilization"
    path = "rfc7951:/memory-statistics/memory-statistic"
    # path = "rfc7951:/interfaces/interface/admin-status"
    response = gnmi_get(address, port, ca_cert, client_cert, client_key, username, password, path)
    pprint(response)

```

```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_1_get.py 
{'notification': [{'alias': None,
                   'atomic': False,
                   'prefix': None,
                   'timestamp': 1793534349710047786,
                   'update': [{'path': 'Cisco-IOS-XE-memory-oper:memory-statistics/memory-statistic[name=Processor]',
                               'val': {'free-memory': '593745228',
                                       'highest-usage': '464713320',
                                       'lowest-usage': '587902940',
                                       'name': 'Processor',
                                       'total-memory': '965966444',
                                       'used-memory': '372221216'}},
                              {'path': 'Cisco-IOS-XE-memory-oper:memory-statistics/memory-statistic[name=reserve '
                                       'Processor]',
                               'val': {'free-memory': '102312',
                                       'highest-usage': '102312',
                                       'lowest-usage': '102312',
                                       'name': 'reserve Processor',
                                       'total-memory': '102404',
                                       'used-memory': '92'}},
                              {'path': 'Cisco-IOS-XE-memory-oper:memory-statistics/memory-statistic[name=lsmpi_io]',
                               'val': {'free-memory': '824',
                                       'highest-usage': '412',
                                       'lowest-usage': '824',
                                       'name': 'lsmpi_io',
                                       'total-memory': '3149400',
                                       'used-memory': '3148576'}}]}]}
(.venv) [root@rocky-linux-1 gnmi]# 
```

### 4.20.2 gnmi_2_update_same_patch.py

gnmi_2_update_same_patch.py
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient
import ssl
from pprint import pprint
from messages.update_message_domain import qytang_update as qytang_update_domain
from messages.update_message_acl import qytang_update as qytang_update_acl


def gnmi_update(address, port, ca_cert, client_cert, client_key, username, password, update_list):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context) as gc:
        response = gc.set(update=update_list, encoding='JSON_IETF')
        return response


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    response = gnmi_update(address, port, ca_cert, client_cert, client_key, username, password, qytang_update_domain)
    # ---------------Update并不会删除原有的配置，只会更新或添加新的配置----------------
    # response = gnmi_update(address, port, ca_cert, client_cert, client_key, username, password, qytang_update_acl)
    pprint(response)
```

messages/update_message_domain.py
```python
qytang_update = [
    (
        '/system/config',   # 路径
        {'domain-name': "qytang.com"}  # leaf的键值对
    )
]
```

```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_2_update_same_patch.py 
{'prefix': None,
 'response': [{'op': 'UPDATE', 'path': 'system/config'}],
 'timestamp': 1793534711523518848}
(.venv) [root@rocky-linux-1 gnmi]# 
```

```
C9800#show run | include domain
no ip domain lookup
ip domain name qytang.com
C9800#
```

### 4.20.3 gnmi_3_delete.py

gnmi_3_delete.py
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient
import ssl
from pprint import pprint


def gnmi_delete(address, port, ca_cert, client_cert, client_key, username, password, delete_list):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context) as gc:
        response = gc.set(delete=delete_list, encoding='JSON_IETF')
        return response


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    response = gnmi_delete(address, port, ca_cert, client_cert, client_key, username, password,
                           ["/system/config/domain-name"])
    pprint(response)

```

```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_3_delete.py 
{'prefix': None,
 'response': [{'op': 'DELETE', 'path': 'system/config/domain-name'}],
 'timestamp': 1793534832813346917}
(.venv) [root@rocky-linux-1 gnmi]# 
```

```
C9800#show run | include domain
no ip domain lookup
C9800#
```

### 4.20.4 gnmi_4_replace_same_put.py 

replace实现增加1条配置和删除1条配置，这是update无法实现的。

gnmi_4_replace_same_put.py 
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient
import ssl
from pprint import pprint
from messages.replace_message import qytang_replace


def gnmi_replace(address, port, ca_cert, client_cert, client_key, username, password, replace_list):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context) as gc:
        response = gc.set(replace=replace_list, encoding='JSON_IETF')
        return response


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    # ----------------------Replace类似于Put，会覆盖原有的配置----------------------
    response = gnmi_replace(address, port, ca_cert, client_cert, client_key, username, password, qytang_replace)
    pprint(response)

```

messages/replace_message.py
```python
qytang_replace = [
    (
        '/acl',  # 路径（Yangsuite右键就可以查看到）
        {"acl-sets": {  # 使用Yangsuite的GET得到数据，然后去除掉state部分就可以了
            "acl-set": [
                {
                    "name": "test",
                    "type": "ACL_IPV4",
                    "config": {
                        "name": "test",
                        "type": "ACL_IPV4"
                    },
                    "acl-entries": {
                        "acl-entry": [
                            {
                                "sequence-id": 10,
                                "config": {
                                    "sequence-id": 10
                                },
                                "ipv4": {
                                    "config": {
                                        "source-address": "1.1.1.1/32",
                                        "destination-address": "2.2.2.0/24",
                                        "protocol": "openconfig-packet-match-types:IP_TCP"
                                    }
                                },
                                "transport": {
                                    "config": {
                                        "source-port": "ANY",
                                        "destination-port": "23"
                                    }
                                },
                                "actions": {
                                    "config": {
                                        "forwarding-action": "ACCEPT",
                                        "log-action": "LOG_NONE"
                                    }
                                }
                            },
                            # {
                            #     "sequence-id": 20,
                            #     "config": {
                            #         "sequence-id": 20
                            #     },
                            #     "ipv4": {
                            #         "config": {
                            #             "source-address": "1.1.1.3/32",
                            #             "destination-address": "3.3.3.0/24",
                            #             "protocol": "openconfig-packet-match-types:IP_UDP"
                            #         }
                            #     },
                            #     "transport": {
                            #         "config": {
                            #             "source-port": "ANY",
                            #             "destination-port": "53"
                            #         }
                            #     },
                            #     "actions": {
                            #         "config": {
                            #             "forwarding-action": "ACCEPT",
                            #             "log-action": "LOG_NONE"
                            #         }
                            #     }
                            # }
                        ]
                    }
                }
            ]
        }
        }
    )
]
```

replace增加1条
```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_4_replace_same_put.py 
{'prefix': None,
 'response': [{'op': 'REPLACE', 'path': 'acl'}],
 'timestamp': 1793536328492310476}
(.venv) [root@rocky-linux-1 gnmi]# 
```

```
C9800#show access-list
    10 permit tcp host 1.1.1.1 2.2.2.0 0.0.0.255 eq telnet
    20 permit udp host 1.1.1.3 3.3.3.0 0.0.0.255 eq domain
```

replace减少1条
```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_4_replace_same_put.py 
{'prefix': None,
 'response': [{'op': 'REPLACE', 'path': 'acl'}],
 'timestamp': 1793536403857479208}
(.venv) [root@rocky-linux-1 gnmi]# 
```

```
C9800#show access-list
    10 permit tcp host 1.1.1.1 2.2.2.0 0.0.0.255 eq telnet
```

### 4.20.5 gnmi_5_sub_interface_state.py

gnmi_5_sub_interface_state.py
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient, telemetryParser
import ssl
from pprint import pprint


# 参考文档
# https://www.youtube.com/watch?v=q2LUXeEgsDU

def gnmi_sub_interface_state(address, port, ca_cert, client_cert, client_key, username, password):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context, no_qos_marking=True) as gc:
        cisco_sub = {
            "subscription": [
                {
                    "path": "openconfig:/interfaces/interface/state/name",
                    # "mode": "on_change",
                    "mode": "sample",
                    "sample_interval": 10000000000
                },
                {
                    "path": "openconfig:/interfaces/interface/state/admin-status",
                    # "mode": "on_change",
                    "mode": "sample",
                    "sample_interval": 10000000000
                },
                {
                    "path": "openconfig:/interfaces/interface/state/oper-status",
                    # "mode": "on_change",
                    "mode": "sample",
                    "sample_interval": 10000000000
                },
                {
                    "path": "openconfig:/interfaces/interface/state/enabled",
                    # "mode": "on_change",
                    "mode": "sample",
                    "sample_interval": 10000000000
                }
                    ],
            # "use_aliases": False,
            "mode": "stream",
            "encoding": "json"
        }
        telemetry_stream = gc.subscribe_stream(subscribe=cisco_sub)
        for telemetry_entry in telemetry_stream:
            # 此处只是打印，后续可以将数据写入数据库
            pprint(telemetry_entry)


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    gnmi_sub_interface_state(address, port, ca_cert, client_cert, client_key, username, password)
```

```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_5_sub_interface_state.py 
{'sync_response': True,
 'update': {'timestamp': 1793536538278035000,
            'update': [{'path': 'interfaces/interface[name=GigabitEthernet1]/state/name',
                        'val': 'GigabitEthernet1'},
                       {'path': 'interfaces/interface[name=GigabitEthernet2]/state/name',
                        'val': 'GigabitEthernet2'},
                       {'path': 'interfaces/interface[name=GigabitEthernet3]/state/name',
                        'val': 'GigabitEthernet3'},
                       {'path': 'interfaces/interface[name=Vlan1]/state/name',
                        'val': 'Vlan1'}]}}
{'update': {'timestamp': 1793536538299105000,
            'update': [{'path': 'interfaces/interface[name=GigabitEthernet1]/state/admin-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=GigabitEthernet2]/state/admin-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=GigabitEthernet3]/state/admin-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=Vlan1]/state/admin-status',
                        'val': 'DOWN'}]}}
{'update': {'timestamp': 1793536538299989000, 'update': []}}
{'sync_response': True}
{'update': {'timestamp': 1793536538314507000,
            'update': [{'path': 'interfaces/interface[name=GigabitEthernet1]/state/oper-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=GigabitEthernet2]/state/oper-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=GigabitEthernet3]/state/oper-status',
                        'val': 'UP'},
                       {'path': 'interfaces/interface[name=Vlan1]/state/oper-status',
                        'val': 'DOWN'}]}}
{'update': {'timestamp': 1793536538315355000, 'update': []}}
{'sync_response': True}
{'update': {'timestamp': 1793536538317763000,
            'update': [{'path': 'interfaces/interface[name=GigabitEthernet1]/state/enabled',
                        'val': True},
                       {'path': 'interfaces/interface[name=GigabitEthernet2]/state/enabled',
                        'val': True},
                       {'path': 'interfaces/interface[name=GigabitEthernet3]/state/enabled',
                        'val': True},
                       {'path': 'interfaces/interface[name=Vlan1]/state/enabled',
                        'val': False}]}}
{'update': {'timestamp': 1793536538319591000, 'update': []}}
{'sync_response': True}
^CException in thread Thread-5 (enqueue_updates):
Traceback (most recent call last):
  File "/usr/lib64/python3.11/threading.py", line 1045, in _bootstrap_inner
    self.run()
  File "/usr/lib64/python3.11/threading.py", line 982, in run
    self._target(*self._args, **self._kwargs)
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1080, in enqueue_updates
    raise error
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1076, in enqueue_updates
    for update in subscription:
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/grpc/_channel.py", line 547, in __next__
    return self._next()
           ^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/grpc/_channel.py", line 965, in _next
    raise self
grpc._channel._MultiThreadedRendezvous: <_MultiThreadedRendezvous of RPC that terminated with:
        status = StatusCode.CANCELLED
        details = "Stream removed (Channel closed!)"
        debug_error_string = "CANCELLED:Stream removed (Channel closed!)"
>
Traceback (most recent call last):
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi/gnmi_5_sub_interface_state.py", line 64, in <module>
    gnmi_sub_interface_state(address, port, ca_cert, client_cert, client_key, username, password)
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi/gnmi_5_sub_interface_state.py", line 51, in gnmi_sub_interface_state
    for telemetry_entry in telemetry_stream:
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1143, in __next__
    result = self.next()
             ^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1155, in next
    return self._next_update(timeout=None)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1210, in _next_update
    return self._get_one_update(timeout=timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1108, in _get_one_update
    return telemetryParser(self._updates.get(block=True, timeout=timeout))
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/queue.py", line 171, in get
    self.not_empty.wait()
  File "/usr/lib64/python3.11/threading.py", line 327, in wait
    waiter.acquire()
KeyboardInterrupt

(.venv) [root@rocky-linux-1 gnmi]# 
```

### 4.20.6 gnmi_5_sub.py

gnmi_5_sub.py
```python
# pip3 install pygnmi
from pygnmi.client import gNMIclient, telemetryParser
import ssl
from pprint import pprint


# 参考文档
# https://www.youtube.com/watch?v=q2LUXeEgsDU

def gnmi_sub(address, port, ca_cert, client_cert, client_key, username, password, sub_path, sample_interval):
    # 配置TLS/SSL
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.load_verify_locations(cafile=ca_cert)
    context.load_cert_chain(certfile=client_cert, keyfile=client_key)

    # 创建gNMI客户端
    target = (address, port)
    with gNMIclient(target=target, username=username, password=password, ssl=context, no_qos_marking=True) as gc:
        cisco_sub = {
            "subscription": [
                        {
                            "path": sub_path,
                            "mode": "sample",
                            'sample_interval': sample_interval
                        }
                    ],
            "use_aliases": False,
            "mode": "stream",
            "encoding": "json"
        }
        telemetry_stream = gc.subscribe_stream(subscribe=cisco_sub)
        for telemetry_entry in telemetry_stream:
            # 此处只是打印，后续可以将数据写入数据库
            pprint(telemetry_entry)


if __name__ == "__main__":
    address = "192.168.31.14"
    port = 9339
    ca_cert = "../cert/ca.cer"
    client_cert = "../cert/gnmiclient.pem"
    client_key = "../cert/gnmiclient-key.pem"
    username = "admin"
    password = "Cisc0123"
    sub_path = "openconfig:/interfaces/interface/state"
    # 在gNMI协议中，sample_interval参数以纳秒(ns)为单位，所以10000000000纳秒等于10秒。
    sample_interval = 10000000000
    gnmi_sub(address, port, ca_cert, client_cert, client_key, username, password, sub_path, sample_interval)
```

```
(.venv) [root@rocky-linux-1 gnmi]# python gnmi_5_sub.py 
{'sync_response': True,
 'update': {'timestamp': 1793536630025286000,
            'update': [{'path': 'interfaces/interface[name=GigabitEthernet1]/state',
                        'val': {'admin-status': 'UP',
                                'counters': {'in-broadcast-pkts': '0',
                                             'in-discards': '0',
                                             'in-errors': '0',
                                             'in-fcs-errors': '0',
                                             'in-multicast-pkts': '0',
                                             'in-octets': '465835895',
                                             'in-unicast-pkts': '718057',
                                             'in-unknown-protos': '0',
                                             'last-clear': '1793530623000000000',
                                             'out-broadcast-pkts': '0',
                                             'out-discards': '0',
                                             'out-errors': '0',
                                             'out-multicast-pkts': '0',
                                             'out-octets': '1138713',
                                             'out-unicast-pkts': '7786'},
                                'enabled': True,
                                'ifindex': 1,
                                'last-change': '1793530841343000000',
                                'name': 'GigabitEthernet1',
                                'oper-status': 'UP',
                                'type': 'iana-if-type:ethernetCsmacd'}},
                       {'path': 'interfaces/interface[name=GigabitEthernet2]/state',
                        'val': {'admin-status': 'UP',
                                'counters': {'in-broadcast-pkts': '0',
                                             'in-discards': '0',
                                             'in-errors': '0',
                                             'in-fcs-errors': '0',
                                             'in-multicast-pkts': '0',
                                             'in-octets': '461159997',
                                             'in-unicast-pkts': '719868',
                                             'in-unknown-protos': '0',
                                             'last-clear': '1793530623000000000',
                                             'out-broadcast-pkts': '0',
                                             'out-discards': '0',
                                             'out-errors': '0',
                                             'out-multicast-pkts': '0',
                                             'out-octets': '79726',
                                             'out-unicast-pkts': '516'},
                                'enabled': True,
                                'ifindex': 2,
                                'last-change': '1793530841365000000',
                                'name': 'GigabitEthernet2',
                                'oper-status': 'UP',
                                'type': 'iana-if-type:ethernetCsmacd'}},
                       {'path': 'interfaces/interface[name=GigabitEthernet3]/state',
                        'val': {'admin-status': 'UP',
                                'counters': {'in-broadcast-pkts': '0',
                                             'in-discards': '0',
                                             'in-errors': '0',
                                             'in-fcs-errors': '0',
                                             'in-multicast-pkts': '0',
                                             'in-octets': '459905802',
                                             'in-unicast-pkts': '718688',
                                             'in-unknown-protos': '0',
                                             'last-clear': '1793530623000000000',
                                             'out-broadcast-pkts': '0',
                                             'out-discards': '0',
                                             'out-errors': '0',
                                             'out-multicast-pkts': '0',
                                             'out-octets': '80572',
                                             'out-unicast-pkts': '518'},
                                'enabled': True,
                                'ifindex': 3,
                                'last-change': '1793530841367000000',
                                'name': 'GigabitEthernet3',
                                'oper-status': 'UP',
                                'type': 'iana-if-type:ethernetCsmacd'}},
                       {'path': 'interfaces/interface[name=Vlan1]/state',
                        'val': {'admin-status': 'DOWN',
                                'counters': {'in-broadcast-pkts': '0',
                                             'in-discards': '0',
                                             'in-errors': '0',
                                             'in-fcs-errors': '0',
                                             'in-multicast-pkts': '0',
                                             'in-octets': '0',
                                             'in-unicast-pkts': '0',
                                             'in-unknown-protos': '0',
                                             'last-clear': '1793530624000000000',
                                             'out-broadcast-pkts': '0',
                                             'out-discards': '0',
                                             'out-errors': '0',
                                             'out-multicast-pkts': '0',
                                             'out-octets': '0',
                                             'out-unicast-pkts': '0'},
                                'enabled': False,
                                'ifindex': 6,
                                'last-change': '1793530835612000000',
                                'name': 'Vlan1',
                                'oper-status': 'DOWN',
                                'type': 'iana-if-type:l3ipvlan'}}]}}
^CException in thread Thread-5 (enqueue_updates):
Traceback (most recent call last):
  File "/usr/lib64/python3.11/threading.py", line 1045, in _bootstrap_inner
    self.run()
  File "/usr/lib64/python3.11/threading.py", line 982, in run
    self._target(*self._args, **self._kwargs)
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1080, in enqueue_updates
    raise error
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1076, in enqueue_updates
    for update in subscription:
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/grpc/_channel.py", line 547, in __next__
    return self._next()
           ^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/grpc/_channel.py", line 965, in _next
    raise self
grpc._channel._MultiThreadedRendezvous: <_MultiThreadedRendezvous of RPC that terminated with:
        status = StatusCode.CANCELLED
        details = "Stream removed (Channel closed!)"
        debug_error_string = "CANCELLED:Stream removed (Channel closed!)"
>
Traceback (most recent call last):
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi/gnmi_5_sub.py", line 48, in <module>
    gnmi_sub(address, port, ca_cert, client_cert, client_key, username, password, sub_path, sample_interval)
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmi/gnmi_5_sub.py", line 32, in gnmi_sub
    for telemetry_entry in telemetry_stream:
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1143, in __next__
    result = self.next()
             ^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1155, in next
    return self._next_update(timeout=None)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1210, in _next_update
    return self._get_one_update(timeout=timeout)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/pygnmi/client.py", line 1108, in _get_one_update
    return telemetryParser(self._updates.get(block=True, timeout=timeout))
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.11/queue.py", line 171, in get
    self.not_empty.wait()
  File "/usr/lib64/python3.11/threading.py", line 327, in wait
    waiter.acquire()
KeyboardInterrupt

(.venv) [root@rocky-linux-1 gnmi]# 
```

