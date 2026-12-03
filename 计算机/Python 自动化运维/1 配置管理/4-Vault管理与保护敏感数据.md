---
笔记版本: "1.0"
创建时间: 2026-10-26
修订时间: 2026-10-26
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 vault介绍
## 1.1 基本介绍

1、vault
管理与保护敏感数据

2、vault产品的官方地址
https://www.vaultproject.io/

3、实际生产环境中可以使用服务器部署vault。

## 1.2 产品基础定位

这是 HashiCorp 公司推出的**企业级集中式机密管理工具**，用于统一管理企业全场景的敏感凭证，解决密码硬编码、分散存储、权限失控、审计缺失等安全问题。

## 1.3 核心管理对象

覆盖全场景敏感数据：设备登录密码、API 访问令牌、SSL/TLS 证书、加密密钥、SNMP 共同体字符串等，是 NetDevOps 场景中管理网络设备认证信息的标准企业级方案。

## 1.4 三类访问入口

- **UI 界面**：可视化管理界面，适合人工运维操作、配置与审计
- **CLI 命令行**：命令行工具，适合脚本调用、自动化流水线集成
- **HTTP API**：标准化接口，适合与 Ansible、Nornir 等自动化工具、业务系统深度集成，运行时动态拉取凭证

# 2 docker部署vault
## 2.1 docker-compose.yml文件

1、部署文件
docker-compose.yml
```yaml
version: '3'
services:
  vault:
    image: vault:1.13.3
    restart: always
    ports:
      - 8200:8200
    cap_add:
      - IPC_LOCK
    environment:
      VAULT_API_ADDR: https://vault.qytopensource.com:8200
      VAULT_LOCAL_CONFIG: '{
        "storage": {"file": {"path": "/vault/file"}},
        "listener": [{"tcp": { "address": "0.0.0.0:8200",
                               "tls_cert_file": "/opt/certs/server.pem",
                               "tls_key_file": "/opt/certs/server-key.pem",
                               "tls_disable": false,
                               "tls_disable_client_certs": true
                               }}],
        "default_lease_ttl": "87600h",
        "max_lease_ttl": "175200h",
        "ui": true}'
    command: server
    volumes:
      - vault_logs:/vault/logs
      - vault_file:/vault/file
      - ./server.pem:/opt/certs/server.pem
      - ./server-key.pem:/opt/certs/server-key.pem

volumes:
  vault_logs:
  vault_file:
```

## 2.2 window10配置DNS域名解析到vault服务器

1、管理员权限，手动修改 hosts 文件。
`Win+R` 输入下述地址，打开 hosts 文件。
```txt
C:\Windows\System32\drivers\etc\hosts
```

2、在 hosts 文件，添加永久解析记录，并保存。
```txt
192.168.31.208  vault.qytopensource.com
```

3、cmd界面刷新缓存
`Win+R` 输入 `cmd`，执行下述dos命令。
```dos
ipconfig /flushdns
```

4、验证是否生效
`Win+R` 输入 `cmd`，执行下述dos命令。
```dos
ping vault.qytopensource.com
```

## 2.3 Vault 启用 HTTPS 加密访问

`ssl` 目录下的 `server.pem`（证书公钥 + 证书链）和 `server-key.pem`（证书私钥）是 HTTPS 加密的核心文件。
根据使用场景（本地测试 / 生产公网），有两种主流的生成 / 获取方式。

### 2.3.1 一、本地开发测试：OpenSSL 生成自签名证书

本地调试、内网测试时，无需正规域名认证，可以用 OpenSSL 工具生成**自签名证书**，自己签发、自己使用。缺点是浏览器会提示「连接不安全」，但完全不影响功能调试。

#### 2.3.1.1 生成步骤

1. **准备 OpenSSL 环境**
    - Linux 系统一般自带，没有的话执行 `yum install openssl` / `apt install openssl`
    - Windows 可通过 Git Bash、WSL 子系统使用，也可安装 Win32OpenSSL 工具。
2. 进入项目的 `ssl` 目录，依次执行两条命令：

```shell
# 1. 生成2048位RSA私钥文件 server-key.pem
openssl genrsa -out server-key.pem 2048

# 2. 基于私钥生成自签名证书 server.pem，有效期3650天
openssl req -new -x509 -key server-key.pem -out server.pem -days 3650 \
  -subj "/C=CN/ST=Hubei/L=Wuhan/O=NetDevOps/OU=Vault/CN=vault.qytopensource.com"
```

#### 2.3.1.2 关键说明

- 生成的两个文件和截图中的文件名完全对应，直接放在 `ssl` 目录下，docker-compose 只读挂载后 Nginx 即可读取。
- `-subj` 参数里的 `CN=` 必须填写你实际使用的域名（如 `vault.qytopensource.com`），否则会出现「域名与证书不匹配」的报错。
- 自签名证书仅适合开发调试，公网环境不建议使用。

#### 2.3.1.3 查看生成的server-key.pem、server.pem

```
[root@rocky-linux-1 ~]# ls -ltr
-rw-------. 1 root root 1704 Oct 26 12:53 server-key.pem
-rw-r--r--. 1 root root 1371 Oct 26 12:54 server.pem
```

### 2.3.2 自己建一套完整 CA
#### 2.3.2.1 一、整体流程概览

```
CA私钥(ca-key.pem) → 自签 → CA根证书(ca.cer)
                              ↓ 用CA私钥签发
server私钥(server-key.pem) → CSR(csr) → server证书(server.pem)
```
最终产物：
- `ca.cer` → 给 Python 客户端信任用
- `server.pem` + `server-key.pem` → 给 Vault 容器用

#### 2.3.2.2 二、操作步骤
##### 2.3.2.2.1 第 0 步：进入工作目录

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/docker_compose
```
建议先把原来的旧证书备份一下，避免覆盖后找不回来：
```
mkdir -p backup_old_certs
mv server.pem server-key.pem ca.cer backup_old_certs/
```

##### 2.3.2.2.2 第 1 步：生成 CA 根私钥（4096 位，无密码）

```
openssl genrsa -out ca-key.pem 4096
```
- 生成 `ca-key.pem`，这是**CA 的核心私钥**，绝对不能泄露，丢了就没法签发新证书了
- 权限建议设为 600：
```
chmod 600 ca-key.pem
```

##### 2.3.2.2.3 第 2 步：自签生成 CA 根证书（带 CA 专用扩展）

先创建一个 OpenSSL 扩展配置文件：
```shell
cat > openssl.cnf << 'EOF'
[req]
distinguished_name = req_distinguished_name
x509_extensions = v3_ca
prompt = no

[req_distinguished_name]
C = CN
ST = Hubei
L = Wuhan
O = NetDevOps
OU = Vault
CN = vault-ca

[v3_ca]
basicConstraints = critical, CA:TRUE, pathlen:2
keyUsage = critical, keyCertSign, cRLSign
subjectKeyIdentifier = hash
authorityKeyIdentifier = keyid:always
EOF
```
 说明：
- `basicConstraints = CA:TRUE`：标记这是 CA 证书，能签发下级证书
- `pathlen:2`：允许下级再签 2 层（根 CA→中间 CA→服务器证书）
- `keyCertSign, cRLSign`：CA 专用用途（签证书、签吊销列表）
- 你可以把 `O`、`CN` 改成自己喜欢的，跟课程的 `O=qytang, CN=qytca` 结构一致就行

然后自签 CA 证书，有效期 20 年：
```
openssl req -x509 -new -key ca-key.pem -sha512 -days 7305 \
  -out ca.cer \
  -config openssl.cnf
```

验证一下 CA 证书：
```
openssl x509 -in ca.cer -noout -subject -issuer -text | grep -E "Subject:|Issuer:|Basic Constraints|Key Usage|Not Before|Not After"
```

##### 2.3.2.2.4 第 3 步：生成服务端私钥

```
openssl genrsa -out server-key.pem 2048
chmod 600 server-key.pem
```
服务端证书用 2048 位就够了，不需要 4096（性能开销）。

##### 2.3.2.2.5 第 4 步：生成服务端 CSR（证书签名请求）

先写一个服务端的 OpenSSL 配置，**重点是 SAN（Subject Alternative Name）**，现代浏览器和 Python 必须校验这个：
```shell
cat > server-csr.cnf << 'EOF'
[req]
distinguished_name = req_distinguished_name
req_extensions = v3_req
prompt = no

[req_distinguished_name]
C = CN
ST = Hubei
L = Wuhan
O = NetDevOps
OU = Vault
CN = vault.qytopensource.com

[v3_req]
subjectAltName = @alt_names

[alt_names]
DNS.1 = vault.qytopensource.com
DNS.2 = localhost
IP.1 = 127.0.0.1
IP.2 = 192.168.31.208
EOF
```
说明：
- `CN` 就是你的 Vault 访问域名
- `alt_names` 里把域名和常用 IP 都加上，不管用哪种方式访问都不会报域名不匹配
- 如果以后还要用其他域名 / IP 访问 Vault，在这里加就行

生成 CSR：
```
openssl req -new -key server-key.pem -out server.csr -config server-csr.cnf
```

##### 2.3.2.2.6 第 5 步：用 CA 私钥签发服务端证书

这一步是整个流程的核心 ——**用刚才生成的 CA 私钥，给 server.csr 签字**：
```
openssl x509 -req -in server.csr \
  -CA ca.cer -CAkey ca-key.pem \
  -CAcreateserial \
  -out server.pem \
  -days 3650 \
  -sha512 \
  -extensions v3_req \
  -extfile server-csr.cnf
```
参数说明：
- `-CA ca.cer -CAkey ca-key.pem`：用我们自己建的根 CA 来签
- `-CAcreateserial`：自动生成 CA 序列号文件（`ca.srl`）
- `-days 3650`：服务端证书有效期 10 年
- `-extensions v3_req -extfile server-csr.cnf`：把第 4 步写的 SAN 扩展带进来

##### 2.3.2.2.7 第 6 步：验证证书链是否正确

**验证 1：server 证书的签发者应该是我们的 CA，不再是自己**
```
openssl x509 -in server.pem -noout -subject -issuer
```
预期输出：
- `subject=...CN=vault.qytopensource.com`
- `issuer=...CN=vault-ca`（不再等于 subject 了，说明是 CA 签的）

**验证 2：server 证书和 CA 证书能对上链**
```
openssl verify -CAfile ca.cer server.pem
```
预期输出：`server.pem: OK`

**验证 3：SAN 里的域名都在**
```
openssl x509 -in server.pem -noout -text | grep -A1 "Subject Alternative Name"
```
应该能看到 `DNS:vault.qytopensource.com`、`IP Address:192.168.31.208` 等。

##### 2.3.2.2.8 第 7 步：修复文件属主（跟之前的坑一样）

Vault 容器里是 UID 100 的进程在读证书，必须改属主：
```
chown 100:100 server-key.pem server.pem
chmod 600 server-key.pem
chmod 644 server.pem
```

##### 2.3.2.2.9 第 8 步：重启 Vault 容器

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/docker_compose
docker compose down
docker compose up -d
docker ps
```
等 5 秒看日志：
```
docker logs docker_compose-vault-1 --tail 10
```
应该看到==>Vault server started!，没有 permission denied。

##### 2.3.2.2.10 第 9 步：把新的 ca.cer 复制到 Python 脚本目录

```
cp ca.cer /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/python_script/
```

#### 2.3.2.3 三、最终目录结构

```
docker_compose/
├── ca.cer           # 根CA证书（公钥，给客户端信任）
├── ca-key.pem       # 根CA私钥（绝密！备份好，别泄露）
├── ca.srl           # CA序列号文件（自动生成）
├── server.pem       # 服务端证书（给Vault用）
├── server-key.pem   # 服务端私钥（给Vault用）
├── server.csr       # 证书签名请求（签发完就可以删了）
├── openssl.cnf      # CA配置文件
├── server-csr.cnf   # server CSR配置文件
└── docker-compose.yml
```

#### 2.3.2.4 四、关键注意事项

1. **`ca-key.pem` 一定要备份好**，放在安全的地方。丢了之后所有用这个 CA 签的证书都得作废重签，客户端也要重新信任新 CA。
2. 以后如果要加新的服务端证书（比如给另一个域名签），重复第 3~7 步就行，不用重新建 CA。
3. 测试环境可以一把梭，但生产环境 CA 私钥应该离线保管，不能放在服务器上。

## 2.4 将server-key.pem、server.pem放入docker-compose.yml文件指定位置

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/docker_compose
rm -rf server.pem server-key.pem
cd /root
mv server.pem server-key.pem /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/docker_compose
```

## 2.5 修改server-key.pem、server.pem文件权限

```
# 3 把两个证书文件属主改成容器内 vault 用户的 UID/GID
chown 100:100 server-key.pem server.pem
chmod 644 server.pem
chmod 600 server-key.pem
```

| 项目       | 详情                                                                                                                                                         |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **错误日志** | `open /opt/certs/server-key.pem: permission denied`                                                                                                        |
| **根本原因** | Vault 官方镜像启动时会降权为 `vault` 用户（UID 100）运行，而宿主机上 `server-key.pem` 属主是 `root:root`、权限 600，容器内 UID 100 的进程读不到私钥 → TLS 监听初始化失败 → 进程退出 → `restart: always` 导致不断重启 |

## 2.6 执行命令，拉起容器

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault
docker compose up -d
```

## 2.7 执行效果

```
(.venv) [root@rocky-linux-1 docker_compose]# docker ps
CONTAINER ID   IMAGE          COMMAND                  CREATED          STATUS          PORTS                                         NAMES
bb3140386e37   vault:1.13.3   "docker-entrypoint.s…"   43 seconds ago   Up 43 seconds   0.0.0.0:8200->8200/tcp, [::]:8200->8200/tcp   docker_compose-vault-1
(.venv) [root@rocky-linux-1 docker_compose]# 
```

## 2.8 登录vault

https://vault.qytopensource.com:8200

1、登录vault
![[Pasted image 20261026131542.png]]

2、下述表示一共5个密钥，解密需要提供3个。
![[Pasted image 20261026131643.png]]

3、查看生成的5个密钥
![[Pasted image 20261026131917.png]]

4、下载生成的5个密钥
vault-cluster-vault-2026-10-26T05_20_47.801Z.json
![[Pasted image 20261026132023.png]]

# 3 配置vault
## 3.1 解锁vault

1、在密钥文件中，取3个keys
vault-cluster-vault-2026-10-26T05_20_47.801Z.json

2、分别填入下述
![[Pasted image 20261026132453.png]]

![[Pasted image 20261026132528.png]]

## 3.2 提供根令牌

1、在密钥文件中，取1个root_token
vault-cluster-vault-2026-10-26T05_20_47.801Z.json

2、提供根令牌
![[Pasted image 20261026133018.png]]

## 3.3 创建和启用密钥引擎

1、创建新的引擎
![[Pasted image 20261026133247.png]]

2、选择引擎
![[Pasted image 20261026133334.png]]

3、启用密钥引擎
![[Pasted image 20261026133510.png]]

## 3.4 创建密钥（cisco_ios/cred）

1、创建密钥
![[Pasted image 20261026133728.png]]

2、填写路径、用户名、密码
![[Pasted image 20261026134023.png]]

## 3.5 创建密钥（cisco_asa/cred）

![[Pasted image 20261026135136.png]]

# 4 python测试访问vault
## 4.1 安装模块

1、查看要安装的模块清单
requirements.txt 
```
# 4 Python == 3.11.5
bcrypt==4.3.0
certifi==2025.1.31
cffi==1.17.1
charset-normalizer==3.4.1
colorama==0.4.6
cryptography==44.0.2
future==1.0.0
hvac==2.3.0
idna==3.10
Jinja2==3.1.6
markdown-it-py==3.0.0
MarkupSafe==3.0.2
mdurl==0.1.2
netmiko==4.5.0
nornir==3.5.0
nornir-jinja2==0.2.0
nornir-netmiko==1.0.1
nornir-utils==0.2.0
ntc_templates==7.8.0
paramiko==3.5.1
pycparser==2.22
Pygments==2.19.1
pygnmi==0.8.15
PyNaCl==1.5.0
pyserial==3.5
PyYAML==6.0.2
requests==2.32.3
rich==14.0.0
ruamel.yaml==0.18.10
ruamel.yaml.clib==0.2.12
scp==0.15.0
six==1.17.0
textfsm==1.1.3
urllib3==2.4.0
```

2、执行批量安装模块
```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir
pip install -r requirements.txt 
```

## 4.2 测试根令牌代码（vault_1_init.py）
### 4.2.1 完整代码

1、认证了，没锁
vault_1_init.py
```python
import hvac
import os

client = hvac.Client(
    # 主机映射 10.10.1.205 vault.qytopensource.com
    url='https://vault.qytopensource.com:8200',
    # 使用权限被控制的令牌
    # token="hvs.REDACTED",
    token="hvs.REDACTED",  # 管理员令牌
    verify=f"{os.path.dirname(os.path.abspath(__file__))}/ca.cer"
)

# 是否认证
print(client.is_authenticated())

# 是否解锁
print(client.sys.is_sealed())
```
```
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/python_script/vault_1_init.py
True
False
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# 
```

## 4.3 测试受限令牌代码（vault_1_init.py）
### 4.3.1 创建访问控制策略

![[Pasted image 20261026160113.png]]

![[Pasted image 20261026161541.png]]

### 4.3.2 用管理员身份创建一个绑定了特定权限策略的新令牌（Token）###

1、查看容器
```
[root@rocky-linux-1 ~]# docker ps
CONTAINER ID   IMAGE          COMMAND                  CREATED          STATUS          PORTS                                         NAMES
bcfe78c40098   vault:1.13.3   "docker-entrypoint.s…"   51 minutes ago   Up 51 minutes   0.0.0.0:8200->8200/tcp, [::]:8200->8200/tcp   docker_compose-vault-1
[root@rocky-linux-1 ~]# 
```

2、进入容器内部
```
[root@rocky-linux-1 ~]# docker exec -it docker_compose-vault-1 sh
/ # 
```
进入 Vault 容器的命令行环境，后面的 `vault` 命令都是在容器里执行的。

3、设置认证 Token
```
/ # export VAULT_TOKEN="hvs.REDACTED"
```
你那个**管理员根令牌**设为环境变量。Vault CLI 每次执行命令都会读这个环境变量，相当于 "登录" 状态 —— 告诉 Vault"我是谁，我有权限做什么"。
> 这一步等价于 Python 代码里 `hvac.Client(token="...")` 的 token 参数。

4、创建新令牌
```
/ # vault token create -policy=qytang-policy -tls-skip-verify
WARNING! The following warnings were returned from Vault:

  * Policy "qytang-policy" does not exist

Key                  Value
---                  -----
token                hvs.REDACTED
token_accessor       gsgmtshPJij2xhQRYRdg7EYc
token_duration       87600h
token_renewable      true
token_policies       ["default" "qytang-policy"]
identity_policies    []
policies             ["default" "qytang-policy"]
/ # 
```
用管理员身份，**签发一个新的子令牌**，这个新令牌会被绑定到 `qytang-policy` 这个权限策略上。
**参数说明：**
- `-policy=qytang-policy`：给新令牌绑定叫 `qytang-policy` 的权限策略。有了这个策略，新令牌就只能做策略允许的操作（比如只能读某个路径下的密钥），而不是像根令牌那样什么都能做。
- `-tls-skip-verify`：跳过 TLS 证书校验（因为容器内 vault CLI 访问 127.0.0.1:8200 时，不信任我们的自签名证书）。

### 4.3.3 完整代码

1、认证了，没锁
vault_1_init.py
```python
import hvac
import os

client = hvac.Client(
    # 主机映射 10.10.1.205 vault.qytopensource.com
    url='https://vault.qytopensource.com:8200',
    # 使用权限被控制的令牌
    token="hvs.REDACTED",
    # token="hvs.REDACTED",  # 管理员令牌
    verify=f"{os.path.dirname(os.path.abspath(__file__))}/ca.cer"
)

# 是否认证
print(client.is_authenticated())

# 是否解锁
print(client.sys.is_sealed())
```
```
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/python_script/vault_1_init.py
True
False
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# 
```

## 4.4 测试获取口令凭证（vault_3_nonir.py）

1、测试获取口令凭证
vault_3_nonir.py
```python
from vault_1_init import client

# vault kv put qytang/cisco_ios/cred username=admin password=Cisc0123
# 获取特定secret的值
read_response = client.secrets.kv.v2.read_secret_version(
    mount_point='qytang',
    path='cisco_ios/cred',
    raise_on_deleted_version=True)

print(read_response['data']['data'])


# vault kv put qytang/cisco_asa/cred username=admin password=Cisc0123 secret=Cisc0123
# 获取特定secret的值
read_response = client.secrets.kv.v2.read_secret_version(
    mount_point='qytang',
    path='cisco_asa/cred',
    raise_on_deleted_version=True)

print(read_response['data']['data'])
```
```
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/vault/python_script/vault_3_nonir.py
True
False
{'password': 'Cisc0123', 'username': 'admin'}
{'password': 'Cisc0qwe', 'secret': 'Cisc0qwe', 'username': 'admin'}
(.venv) [root@rocky-linux-1 opensourcesoftware-2026]# 
```
