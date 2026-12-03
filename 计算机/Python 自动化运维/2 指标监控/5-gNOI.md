---
笔记版本: "1.0"
创建时间: 2026-11-01
修订时间: 2026-11-01
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 gNOI

1、gNOI介绍
![[full-netdevops.png]]

| 原文                                                                                                                   | 中文释义                                                 |
| -------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- |
| gNOI（gRPC Network Operations Interface）是与 gNMI（gRPC Network Management Interface）配套使用的网络操作接口，主要由 OpenConfig 项目定义和开发。 | gNOI 全称 gRPC 网络操作接口，和 gNMI 是配套关系，同属 OpenConfig 标准体系。 |
| gNOI 提供了一组 RPC（远程过程调用）接口，专门用于网络设备的操作和管理任务。                                                                           | 它是一组 gRPC RPC 接口，专门做设备层面的运维操作。                       |

2、C9800查看支持的服务
```
C9800#show gnxi state detail

GNOI
====

Cert Management service
------------------------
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
```

| 服务名                                 | Admin 状态      | Oper 状态  | 平台支持                                   | 红色标注 |
| ----------------------------------- | ------------- | -------- | -------------------------------------- | ---- |
| **Cert Management service**（证书管理服务） | Enabled（已开启）  | Up（运行正常） | 支持                                     | 证书管理 |
| **OS Image service**（操作系统镜像服务）      | Disabled（未开启） | Up       | Not supported on this platform（本平台不支持） | 镜像管理 |
| **Factory Reset service**（恢复出厂设置服务） | Enabled（已开启）  | Up       | Not supported on this platform（本平台不支持） | 重置   |

3、gNOI 应用场景
① 设备生命周期管理：远程执行重启、软件更新、备份恢复等
② 证书管理：自动化证书颁发和更新，保障通信安全
③ 网络诊断：远程执行网络测试和监控，快速定位故障

4、gNOI 与 gNMI 的关系
gNMI 管**配置下发 + 遥测数据获取**（业务面）；gNOI 管**设备操作管理**（运维面）；两者配套使用，覆盖从配置到故障排除的全流程

## 1.1 gNOI 在 C9800 上的实际支持情况

从命令输出可以看到，不同服务在不同设备平台上支持度不一样：

|gNOI 服务|C9800 无线控制器支持情况|说明|
|---|---|---|
|Cert Management（证书管理）|✅ 已启用且运行正常|这是实验会重点用的服务|
|OS Image（固件升级）|❌ 本平台不支持|C9800-CL 虚拟控制器暂不支持 gNOI 固件升级|
|Factory Reset（恢复出厂）|❌ 本平台不支持|虚拟平台不支持远程重置|

> 实验注意：不是所有 gNOI 服务在所有设备上都能用，做实验前先用 `show gnxi state detail` 确认哪些服务 Enabled 且 Supported。

## 1.2 gNOI vs gNMI 职责划分（核心记忆点）

|维度|gNMI|gNOI|
|---|---|---|
|全称|gRPC Network **Management** Interface|gRPC Network **Operations** Interface|
|关注点|设备**配置** + **数据采集**|设备**操作** + **运维动作**|
|典型操作|Set（配接口）、Get（查状态）、Subscribe（订阅遥测）|Reboot（重启）、File（传文件）、Cert（装证书）、FactoryReset（重置）|
|类比|管 "业务"|管 "机器"|

> 一句话：**gNMI 是远程桌面里的业务操作，gNOI 是远程电源按钮和机箱维护**。

## 1.3 `show gnxi state detail` 排错用法

这是 Cisco IOS XE 上查看 gNMI/gNOI 服务状态的统一命令：

- **Admin state**：配置层面是否开启（Enabled/Disabled）
- **Oper status**：实际运行状态（Up/Down）
- **Supported**：当前硬件 / 版本是否支持该服务
- 排错时：如果 Admin 是 Enabled 但 Oper 是 Down，说明服务启动失败（常见原因：证书没配好、端口被占、时间不对）

## 1.4 证书管理服务为什么是重点

gNOI Cert Management 是实际生产中最常用的 gNOI 服务：

- 网络规模大了之后，设备 TLS 证书到期需要批量轮换，手工登录每台设备换证书不现实
- gNOI Cert 服务可以自动化完成：生成 CSR → 签发证书 → 安装到设备 → 轮换过期证书
- 这也是为什么前面实验反复强调 "配置好时区和时间"—— 证书校验全靠时间

## 1.5 后续实验预告

结合这页输出，后续实验应该会聚焦在**证书管理**这个可用服务上：

1. 在 C9800 上开启 gNOI Cert 服务
2. 用 gNMIc 工具生成证书请求
3. 自动化完成证书安装和 gNMI/gNOI 通道建立
4. 验证 gNMIc 能正常通过 TLS 连接设备

# 2 实战案例
## 2.1 准备 Dockerfile

在 docker-compose.gnoi-cert.yml 所在目录准备 Dockerfile.gnoi-cert。当前放在 gnoi 目录。

执行命令:
```
FROM golang:1.26.3-bookworm AS builder

ARG GNOI_CERT_VERSION=v0.0.0-20260330231618-987664c754f1

ENV PATH="/usr/local/go/bin:${PATH}"
ENV GOPROXY=https://goproxy.cn,direct # ← 新增

RUN go install github.com/google/gnxi/gnoi_cert@${GNOI_CERT_VERSION}

FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /go/bin/gnoi_cert /usr/local/bin/gnoi_cert

WORKDIR /cert

ENTRYPOINT ["gnoi_cert"]

```

## 2.2 准备 Docker Compose

在同一个目录准备 docker-compose.gnoi-cert.yml。

证书文件保留在上一级 ../cert 目录，Compose 会把它映射到容器里的 /cert。容器工作目录也是 /cert，所以后面的命令继续使用 ./ca.cer 和 ./ca-key.pem。

执行命令:
```
services:
  gnoi-cert:
    build:
      context: .
      dockerfile: Dockerfile.gnoi-cert
      args:
        GNOI_CERT_VERSION: v0.0.0-20260330231618-987664c754f1
    image: local/gnoi-cert:v0.0.0-20260330231618-987664c754f1
    working_dir: /cert
    volumes:
      - ../cert:/cert
```

## 2.3 构建 gnoi_cert 容器镜像

后续所有 docker compose -f docker-compose.gnoi-cert.yml ... 命令都在 docker-compose.gnoi-cert.yml 所在目录执行。当前 compose 文件放在 gnoi 目录，所以先进入 gnoi 目录。

执行命令:
```
cd /opensourcesoftware/open_source_software_2_1_telegraf_influxdb_grafana/MDT\(gnmi,gnoi\)/gnoi
docker compose -f docker-compose.gnoi-cert.yml build
```

## 2.4 查看 gnoi_cert 帮助

执行命令:
```
docker compose -f docker-compose.gnoi-cert.yml run --rm gnoi-cert -h
```
执行结果:
```
(.venv) [root@rocky-linux-1 gnoi]# docker compose -f docker-compose.gnoi-cert.yml run --rm gnoi-cert -h
Container gnoi-gnoi-cert-run-1f76b1af8546 Creating 
Container gnoi-gnoi-cert-run-1f76b1af8546 Created 
Usage of gnoi_cert:
  -alsologtostderr
        log to standard error as well as files
  -ca string
        CA certificate file.
  -ca_key string
        CA private key file.
  -cert string
        Certificate file.
  -cert_id string
        Certificate Management certificate ID.
  -cert_ids string
        Comma separated list of Certificate Management certificate IDs for revoke operation
  -country string
        Country in CSR parameters (default "CH")
  -insecure
        Skip TLS validation.
  -ip_address string
        IP address in CSR parameters (default "127.0.0.1")
  -key string
        Private key file.
  -log_backtrace_at value
        when logging hits line file:N, emit a stack trace
  -log_dir string
        If non-empty, write log files in this directory
  -log_link string
        If non-empty, add symbolic links in this directory to the log files
  -logbuflevel int
        Buffer log messages logged at this level or lower (-1 means don't buffer; 0 means buffer INFO only; ...). Has limited applicability on non-prod platforms.
  -logtostderr
        log to standard error instead of files
  -min_key_size uint
        Minimum key size (default 1024)
  -notls
        Disable TLS validation. If true, no need to specify TLS related options.
  -op string
        Certificate Management operation, one of: provision, install, rotate, get, revoke, check (default "get")
  -organization string
        Organization in CSR parameters (default "OpenConfig")
  -organizational_unit string
        Organizational unit in CSR parameters (default "gNxI")
  -other_cas string
        Other CA certificate files that will get sent in the CA bundle but are not used to establish a connection or sign the CSR. Only filename prefix required. Suffixes assumed to be .pem and .key
  -password string
        The password matching the provided username.
  -state string
        State in CSR parameters (default "ZRH")
  -stderrthreshold value
        logs at or above this threshold go to stderr (default 2)
  -target_addr string
        The target address in the format of host:port (default "localhost:9339")
  -target_name string
        The target name used to verify the hostname returned by TLS handshake
  -time_out duration
        Timeout for the operation, 5 seconds by default (default 5s)
  -username string
        If specified, uses username/password credentials.
  -v value
        log level for V logs
  -vmodule value
        comma-separated list of pattern=N settings for file-filtered logging

panic calling String method on zero glog.vModuleFlag for flag vmodule: runtime error: invalid memory address or nil pointer dereference
(.venv) [root@rocky-linux-1 gnoi]# 
```

## 2.5 使用 gNOI 加载证书

执行命令:
```
docker compose -f docker-compose.gnoi-cert.yml run --rm gnoi-cert \
  -target_addr 192.168.31.14:9339 \
  -op provision \
  -target_name qytwlc9800 \
  -alsologtostderr \
  -username admin \
  -password Cisc0123 \
  -organization "qytang org" \
  -ip_address 192.168.31.14 \
  -time_out=10s \
  -min_key_size=2048 \
  -cert_id gnxi-install-trustpoint \
  -state BJ \
  -country CN \
  -ca ./ca.cer \
  -ca_key ./ca-key.pem
```

```
(.venv) [root@rocky-linux-1 gnoi]# docker compose -f docker-compose.gnoi-cert.yml run --rm gnoi-cert \
  -target_addr 192.168.31.14:9339 \
  -op provision \twlc9800 \
  -target_name qytwlc9800 \
  -alsologtostderr \
  -username admin \3 \
  -password Cisc0123 \g org" \
  -organization "qytang org" \
  -ip_address 192.168.31.14 \
  -time_out=10s \048 \
  -min_key_size=2048 \l-trustpoint \
  -cert_id gnxi-install-trustpoint \
  -state BJ \ \
  -country CN \\
  -ca ./ca.cer \ey.pem
  -ca_key ./ca-key.pem
Container gnoi-gnoi-cert-run-c30cba8d3785 Creating 
Container gnoi-gnoi-cert-run-c30cba8d3785 Created 
I1101 08:59:56.809505       1 gnoi_cert.go:183] Install success
(.venv) [root@rocky-linux-1 gnoi]# 
```

这一步会把证书加载到网络设备上，证书 ID 是 `gnxi-install-trustpoint`。

```
C9800#show run | sec crypto pki trustpoint
crypto pki trustpoint TP-self-signed-3791287955
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-3791287955
 revocation-check none
 rsakeypair TP-self-signed-3791287955
 hash sha256
crypto pki trustpoint SLA-TrustPoint
 enrollment pkcs12
 revocation-check crl
 hash sha256
crypto pki trustpoint qytgnmi
 enrollment pkcs12
 revocation-check none
 rsakeypair qytgnmi
 hash sha256
crypto pki trustpoint gnxi-install-trustpoint
 enrollment terminal pem
 subject-name st=BJ,c=CN,ou=gNxI,o=qytang org,cn=qytwlc9800
 revocation-check none
 rsakeypair gnxi-install-trustpoint
 hash sha256
C9800#
```

## 2.6 查看证书

在网络设备 CLI 上查看刚刚加载的证书。

执行命令:
```
C9800#show crypto pki cert gnxi-install-trustpoint
```
执行结果:
```
C9800#show crypto pki cert gnxi-install-trustpoint
Certificate
  Status: Available
  Certificate Serial Number (hex): 0AEC081304DBA043F9D335BA271B8CFC
  Certificate Usage: General Purpose
  Issuer: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Subject:
    Name: qytwlc9800
    IP Address: 192.168.31.14
    cn=qytwlc9800
    ou=gNxI
    o=qytang org
    st=BJ
    c=CN
  Validity Date: 
    start date: 15:59:55 GMT Nov 1 2026
    end   date: 16:59:55 GMT Nov 1 2027
  Associated Trustpoints: gnxi-install-trustpoint 
  Storage: nvram:qytca#8CFC.cer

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
  Associated Trustpoints: Trustpool gnxi-install-trustpoint qytgnmi 
  Storage: nvram:qytca#161CCA.cer


C9800#
```

## 2.7 修改 gnxi 的证书到 gnxi-install-trustpoint

在网络设备 CLI 上把 gNxI 使用的 trustpoint 切换到刚刚加载的证书。

执行命令:
```
conf t
gnxi secure-trustpoint gnxi-install-trustpoint
```

## 2.8 更新证书

使用 `rotate` 更新 `gnxi-install-trustpoint` 证书。

执行命令:
```
docker compose -f docker-compose.gnoi-cert.yml run --rm gnoi-cert \
  -target_addr 192.168.31.14:9339 \
  -op rotate \
  -target_name qytwlc9800 \
  -username admin \
  -password Cisc0123 \
  -ip_address 192.168.31.14 \
  -cert_id gnxi-install-trustpoint \
  -ca ./ca.cer \
  -ca_key ./ca-key.pem
```

```
C9800#show crypto pki certificates 
Certificate
  Status: Available
  Certificate Serial Number (hex): 0AEC081304DBA043F9D335BA271B8CFC
  Certificate Usage: General Purpose
  Issuer: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Subject:
    Name: qytwlc9800
    IP Address: 192.168.31.14
    cn=qytwlc9800
    ou=gNxI
    o=qytang org
    st=BJ
    c=CN
  Validity Date: 
    start date: 15:59:55 GMT Nov 1 2026
    end   date: 16:59:55 GMT Nov 1 2027
  Associated Trustpoints: gnxi-install-trustpoint 
  Storage: nvram:qytca#8CFC.cer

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
  Storage: nvram:qytca#2F5A.cer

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
  Associated Trustpoints: Trustpool gnxi-install-trustpoint qytgnmi 
  Storage: nvram:qytca#161CCA.cer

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

```
C9800#show crypto pki certificates
Certificate
  Status: Available
  Certificate Serial Number (hex): 00FB3D44717F5EF47EB75027509AB029FF
  Certificate Usage: General Purpose
  Issuer: 
    cn=qytca
    o=qytang
    l=beijing
    st=beijing
    c=CN
  Subject:
    Name: qytwlc9800
    IP Address: 192.168.31.14
    cn=qytwlc9800
    ou=gNxI
    o=OpenConfig
    st=ZRH
    c=CH
  Validity Date: 
    start date: 16:08:43 GMT Nov 1 2026
    end   date: 17:08:43 GMT Nov 1 2027
  Associated Trustpoints: gnxi-install-trustpoint 
  Storage: nvram:qytca#29FF.cer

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
  Storage: nvram:qytca#2F5A.cer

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
  Associated Trustpoints: gnxi-install-trustpoint Trustpool qytgnmi 
  Storage: nvram:qytca#161CCA.cer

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
