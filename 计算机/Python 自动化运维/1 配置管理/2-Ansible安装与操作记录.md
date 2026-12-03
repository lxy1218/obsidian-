---
笔记版本: "1.0"
创建时间: 2026-10-24
修订时间: 2026-10-25
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 创建并进入虚拟环境
## 1.1 创建python虚拟环境

1、cursor软件，创建虚拟环境
快捷键：Ctrl + Shift + P
Python Create Environment
Venv

2、选择Linux已安装的Python版本。

## 1.2 选择Python解释器

1、cursor软件，选择Python解释器
快捷键：Ctrl + Shift + P
python select interpreter

## 1.3 进入python虚拟环境

1、进入python虚拟环境
```shell
source .venv/bin/activate
```

# 2 安装 Ansible Core

1、命令
```shell
python -m pip install --upgrade pip
# 不带中国镜像源
python -m pip install "ansible-core==2.16.4" 
# 带中国镜像源
python -m pip install -i https://mirrors.aliyun.com/pypi/simple/ "ansible-core==2.16.4" 
```

2、确认当前使用的是虚拟环境中的 Ansible
```shell
which ansible
```
```
/root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/ansible
```

3、查看 Ansible 版本
```shell
ansible --version
```
```
ansible [core 2.16.4]
  config file = None
  configured module search path = ['/root/.ansible/plugins/modules', '/usr/share/ansible/plugins/modules']
  ansible python module location = /root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/ansible
  ansible collection location = /root/.ansible/collections:/usr/share/ansible/collections
  executable location = /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/ansible
  python version = 3.11.13 (main, Jun  1 2026, 00:00:00) [GCC 11.5.0 20240719 (Red Hat 11.5.0-14)] (/root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python)
  jinja version = 3.1.6
  libyaml = True
```

# 3 生成并配置 ansible.cfg

1、执行位置
```shell
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible
```

2、生成完整的 `ansible.cfg` 模板
```shell
ansible-config init --disabled > ansible.cfg
```

3、在 ​ansible.cfg​ 中配置以下关键参数
```
host_key_checking=False
inventory=/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/hosts.yaml
```
说明：
- `host_key_checking=False`：关闭 SSH 主机密钥检查。
- `inventory=.../hosts.yaml`：指定 inventory 文件为当前 Ansible 项目下的 `hosts.yaml`。

# 4 安装网络设备 Collection 模块
## 4.1 直接安装

1、安装网络设备 Collection
```shell
ansible-galaxy collection install \
  ansible.netcommon:8.5.2 \
  cisco.ios:11.4.1 \
  cisco.asa:6.1.0 \
  community.general:11.4.7
```

2、这些 collection 的作用
- `ansible.netcommon`：提供 `network_cli` 等网络连接插件。
- `cisco.ios`：提供 Cisco IOS / IOS XE 支持。
- `cisco.asa`：提供 Cisco ASA 支持。
- `community.general`：提供 `community.general.mail` 等通用模块，本实验用于发送邮件通知。
- 为了保证实验环境可重复，collection 安装时固定版本。
- 当前 Ansible Core 版本为 `2.16.4`，`community.general 11.4.7` 已验证没有版本兼容警告。

3、查看已安装的 collection
```shell
ansible-galaxy collection list
```
```
# /root/.ansible/collections/ansible_collections
Collection        Version
----------------- -------
ansible.netcommon 8.5.2  
ansible.utils     6.1.1  
cisco.asa         6.1.0  
cisco.ios         11.4.1 
community.general 11.4.7 
```

## 4.2 离线安装

1、下载网址
https://galaxy.ansible.com/ui/

# 5 安装 SSH 依赖

1、执行位置
```shell
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible
```

2、安装 SSH 依赖
```shell
pip3 install ansible-pylibssh
pip3 install paramiko
```
说明：
- 当前终端已经激活 `.venv`，所以这里的依赖会安装到虚拟环境中。
- `ansible-pylibssh` 和 `paramiko` 都是 Ansible 连接网络设备时常用的 SSH 相关依赖。

# 6 主机名解析

`hosts.yaml` 中 `c8kv2.qytopensource.com` 没有单独配置 `ansible_host`，因此 Ansible 真正连接这个设备时，需要控制端能够解析这个主机名。

1、当前实验环境通过 `/etc/hosts` 做本地主机名解析：
```shell
vim /etc/hosts
```
加入以下记录：
```
192.168.31.12  c8kv2.qytopensource.com
```

说明：
- `C8Kv1` 在 `hosts.yaml` 中已经写了 `ansible_host: 192.168.31.11，所以不依赖主机名解析。
- `c8kv2.qytopensource.com` 没有写 `ansible_host`，所以 Ansible 会把 inventory 里的主机名当作连接地址使用。
- 如果没有 DNS 记录，也没有 `/etc/hosts` 记录，执行真正的网络设备模块时会解析失败。

# 7 ASA group_vars 兼容设置

1、执行位置
```shell
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible
```

2、ASA group_vars 兼容设置
ASA 的 group 变量文件为：
```
group_vars/ASAs
```
当前需要增加以下设置：
```
ansible_libssh_hostkeys: ssh-rsa
```
说明：
- 当前 Ansible 通过 `network_cli` 连接网络设备，SSH 类型自动选择为 `libssh`。
- ASA SSH 服务端提供的 host key 算法是 `ssh-rsa`。
- 新版本客户端默认更偏向较新的 host key 算法，如果没有允许 `ssh-rsa`，会出现类似错误：
```
kex error : no match for method server host key algo:
server [ssh-rsa],
client [ssh-ed25519,ecdsa-sha2-nistp521,ecdsa-sha2-nistp384,ecdsa-sha2-nistp256,...]
```
加入 `ansible_libssh_hostkeys: ssh-rsa` 后，表示允许 libssh 接受 ASA 提供的 `ssh-rsa` host key 算法。

# 8 测试 C8Kv

1、执行位置
```shell
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible
```

2、测试 C8Kv
使用 Cisco IOS 模块执行只读命令，验证 Ansible 是否可以真正连接设备并执行 CLI 命令：
```shell
ansible C8Kv -i hosts.yaml -m cisco.ios.ios_command -a "commands='show clock'" -o
```
有效测试输出：
```
c8kv2.qytopensource.com | SUCCESS => {"changed": false,"stdout": ["*17:47:32.776 UTC Sun Oct 25 2026"],"stdout_lines": [["*17:47:32.776 UTC Sun Oct 25 2026"]]}
C8Kv1 | SUCCESS => {"changed": false,"stdout": ["*17:47:32.818 UTC Sun Oct 25 2026"],"stdout_lines": [["*17:47:32.818 UTC Sun Oct 25 2026"]]}
```

# 9 测试 ASA

1、执行位置
```shell
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible
```

2、测试 ASA
使用 Cisco ASA 模块执行只读命令，验证 Ansible 是否可以真正连接设备并执行 CLI 命令：
```shell
ansible ASA -i hosts.yaml -m cisco.asa.asa_command -a "commands='show clock'" -o
```
有效测试输出：
```
ASA | SUCCESS => {"changed": false,"stdout": ["18:02:02.669 UTC Sun Oct 25 2026"],"stdout_lines": [["18:02:02.669 UTC Sun Oct 25 2026"]]}
```
说明：
- IOS / IOS-XE 设备使用 `cisco.ios.ios_command`。
- ASA 设备使用 `cisco.asa.asa_command`。
- `show clock` 是只读命令，输出短，适合作为连接测试命令。
- 如果 `show clock` 成功，说明 Ansible 已经真正连接到设备，并成功执行了设备 CLI 命令。

# 10 文件清单
## 10.1 清单概要

ansible.cfg     ansible配置文件
hosts.yaml     yaml格式的主机清单
hosts              一般格式的主机清单
group_vars    组变量目录
	ASAs
	C8Kv

## 10.2 清单详细

1、ansible.cfg   
```
host_key_checking=False
inventory=/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/hosts.yaml
```

2、hosts.yaml
```yaml
# https://docs.ansible.com/ansible/latest/inventory_guide/intro_inventory.html
# ansible.cfg有如下配置
# inventory      = /etc/ansible/hosts.yaml
C8Kv:
  hosts:
    C8Kv1:
      ansible_host: 192.168.31.11
    c8kv2.qytopensource.com:
  # 可以注释掉下面部分， 使用group_vars---C8Kv
  vars:
    ansible_password: Cisc0123
    ansible_user: admin
    ansible_connection: network_cli
    # 可能的选项 https://docs.ansible.com/ansible/latest/network/user_guide/platform_index.html#platform-options
    ansible_network_os: cisco.ios.ios

ASAs:
  hosts:
    ASA:
      ansible_host: 192.168.31.13
  # 可以注释掉下面部分， 使用group_vars---ASAs
  vars:
    ansible_become: true
    ansible_become_method: enable
    ansible_become_password: Cisc0qwe
    ansible_password: Cisc0qwe
    ansible_user: admin
    ansible_connection: network_cli
    # 可能的选项 https://docs.ansible.com/ansible/latest/network/user_guide/platform_index.html#platform-options
    ansible_network_os: cisco.asa.asa
    # 核心修复：禁用公钥认证，强制使用密码
    ansible_ssh_common_args: '-o PubkeyAuthentication=no -o PreferredAuthentications=password'
```

3、hosts
```
[C8Kv1]
192.168.31.11

[C8Kv2]
192.168.31.12

[C8Kv:children]
C8Kv1
C8Kv2

[C8Kv:vars]
ansible_password='Cisc0123'
ansible_user='admin'
ansible_connection=network_cli
ansible_network_os=cisco.ios.ios

[ASA]
192.168.31.13

[ASA:vars]
ansible_become=yes
ansible_become_method=enable
ansible_become_password='Cisc0qwe'
ansible_password='Cisc0qwe'
ansible_user='admin'
ansible_connection=network_cli
ansible_network_os=cisco.asa.asa
```

4、group_vars/ASAs
```
ansible_become: true
ansible_become_method: enable
ansible_become_password: Cisc0qwe
ansible_password: Cisc0qwe
ansible_user: admin
ansible_connection: network_cli
ansible_network_os: cisco.asa.asa
ansible_libssh_hostkeys: ssh-rsa
```

5、group_vars/C8Kv
```
ansible_password: Cisc0123
ansible_user: admin
ansible_connection: network_cli
# 可能的选项 https://docs.ansible.com/ansible/latest/network/user_guide/platform_index.html#platform-options
ansible_network_os: cisco.ios.ios
```

## 10.3 说明
### 10.3.1 hosts和hosts.yaml的区别

`hosts`（通常为 INI 格式）和 `hosts.yaml`（YAML 格式）**本质上都是 Ansible 的 Inventory（主机资产清单）文件，核心功能完全一致**—— 都是用来定义受控主机、主机分组、连接参数与业务变量。二者唯一的核心区别是**文件格式语法与结构化能力不同**，文件名本身没有强制约束（可以自定义为任意名称，通过 `-i` 参数指定即可）。
