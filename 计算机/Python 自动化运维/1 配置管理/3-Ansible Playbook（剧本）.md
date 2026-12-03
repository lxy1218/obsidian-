---
笔记版本: "1.0"
创建时间: 2026-10-24
修订时间: 2026-10-26
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 Ansible Playbook
## 1.1 基本介绍

Playbook 是由一个或多个 "play" 组成的列表。
play 的主要功能在于将事先归为一组的主机装扮成事先通过 ansible 中的 task 定义好的角色。
从根本上来讲，所谓的 task 无非是调用 ansible 的一个 module。
将多个 play 组织在一个 playbook 中，即可以让他们联通起来按事先编排的机制同唱一台大戏。

## 1.2 重要操作
### 1.2.1 merged、replaced、overridden、deleted对比

这四个取值是 **Ansible 网络资源模块（Resource Modules）** 中`state`参数的核心选项，属于声明式配置能力 —— 你只需要定义「目标配置状态」，模块会自动对比设备当前配置、计算差异并执行变更。

| 状态值          | 作用范围           | 对现有未定义配置的处理 | 风险等级   | 核心定位      |
| ------------ | -------------- | ----------- | ------ | --------- |
| `merged`     | 仅修改 / 新增定义的配置项 | 全部保留        | 低（最安全） | 增量配置、局部修改 |
| `replaced`   | 仅覆盖指定的资源实例     | 同类型其他资源全部保留 | 中      | 指定资源的全量更新 |
| `overridden` | 覆盖整类资源的全部配置    | 全部删除        | 高      | 全量基线强制对齐  |
| `deleted`    | 删除指定 / 全部资源    | 指定外的保留 / 全删 | 中 - 高  | 配置清理      |

### 1.2.2 场景举例

我们先设定一个基准场景：
> 设备当前已有配置：VLAN 10（名称 HR）、VLAN 20（名称 IT）、VLAN 30（名称 Finance） 
> Playbook 中定义的目标配置：仅写了 VLAN 10（名称 HR-New）、VLAN 40（名称 Market）

1、`merged`（合并，默认值）
- **核心逻辑**：将你定义的配置**增量合并**到设备现有配置中。
- **行为规则**：
    - 只新增、修改你在 Playbook 中定义的配置项；
    - **完全保留设备上所有未定义的现有配置**，不会删除任何已有内容。
- **示例执行结果**： VLAN 10 名称更新为 HR-New，新增 VLAN 40；VLAN 20、VLAN 30 完全保留原有配置。
- **典型场景**：日常增量配置下发、局部参数修改，是最安全、使用频率最高的模式，也是模块的默认值。

2、`replaced`（替换）
- **核心逻辑**：**仅替换你明确指定的资源实例的完整配置**，同类型其他资源完全不受影响。
- **行为规则**：
    - 针对你列出的每一个资源对象（比如指定的某几个 VLAN、某几个接口），用 Playbook 中的配置**完整覆盖该对象的所有属性**，未定义的属性会恢复为默认值；
    - 同类型下未列出的其他资源（其他 VLAN、其他接口），原样保留、不做任何修改。
- **示例执行结果**： VLAN 10 的所有配置被替换为你定义的内容（未写的描述、MTU 等属性会被清空 / 恢复默认），新增 VLAN 40；VLAN 20、VLAN 30 完全保留原有配置。
- **典型场景**：修改单个 / 多个指定资源的完整配置，比如重置某几个接口的全量参数、更新某几条 ACL 的完整规则，不影响其他同类型配置。

3、`overridden`（全局覆盖）
- **核心逻辑**：**对整类资源做全局强制对齐**，最终设备上该类资源的配置与 Playbook 定义完全一致。
- **行为规则**：
    - 用 Playbook 中定义的所有配置，**完全覆盖设备上该类型的全部现有配置**；
    - 所有你未在 Playbook 中定义的同类型资源，都会被自动删除。
- **示例执行结果**： 设备最终仅保留 VLAN 10、VLAN 40，原有 VLAN 20、VLAN 30 会被全部删除。
- **典型场景**：全量配置基线对齐、整网配置标准化，确保设备配置与定义 100% 一致，无多余配置。
- **注意**：风险等级最高，误操作会批量删除配置，生产环境必须先做模拟测试（`--check`）。

4、`deleted`（删除）
- **核心逻辑**：删除指定的资源实例，或清空整类资源。
- **两种用法**：
    1. 指定具体资源：仅删除你列出的资源对象，其余全部保留；
    2. 不指定任何资源（空配置）：直接删除设备上该类型的全部资源。
- **示例执行结果**： 若指定 VLAN 10，则仅删除 VLAN 10；若不写任何 VLAN 仅设`state: deleted`，则删除设备上所有 VLAN。
- **典型场景**：批量清理废弃配置、移除指定的资源对象。

# 2 Playbook基础：给多台路由器、防火墙，配置简单配置（basic.yaml）
## 2.1 文件清单

1、配置文件清单
ansible.cfg     ansible配置文件
hosts.yaml     yaml格式的主机清单
hosts              一般格式的主机清单
group_vars    组变量目录
	ASAs
	C8Kv

2、业务文件清单
basic.yaml     剧本代码

## 2.2 剧本代码

basic.yaml
```yaml
---
- name: 配置C8Kv1路由器
  hosts: C8Kv1  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  tasks:  # 开始任务
    - name: 配置接口IP地址
      cisco.ios.ios_l3_interfaces:
        config:
          - name: GigabitEthernet2
            ipv4:
              - address: "137.78.5.254/24"
          - name: GigabitEthernet3
            ipv4:
              - address: "61.128.1.1/24"
              - address: 192.168.3.1/24
                secondary: true
        # state: merged       # 合并配置：只添加或修改这里写到的接口L3配置，不删除其他已有配置
        state: replaced     # 替换配置：只替换这里写到的接口L3配置，例如Gi3下原有的IP会以这里为准
        # state: overridden   # 覆盖配置：设备上所有接口的L3配置都以这里为准，未写到的接口L3配置会被删除 ~~~~ Gi1会被清空配置(危险)
    - name: 打开接口，做接口描述
      cisco.ios.ios_interfaces:
        config:
          - name: GigabitEthernet2
            description: 'Network Link to Win7'
            enabled: true
          - name: GigabitEthernet3
            description: 'Network Link to C8Kv2'
            enabled: true
        state: merged
        # 1. merged
        # 将指定的配置与现有配置合并
        # 不会删除现有的其他配置
        # 适用场景：想要添加或修改配置，但不影响其他配置时
        # 最安全的选项，建议日常使用
        # 2. replaced
        # 替换指定父级下的所有配置
        # 只替换指定的部分，其他配置保持不变
        # 适用场景：想要完全重置某个特定功能的配置时（如某个接口的所有配置）
        # 3. overridden
        # 用新配置完全覆盖设备上的所有现有配置
        # 会删除所有不在 playbook 中指定的配置
        # 适用场景：完全重置设备配置时
        # 风险最高，使用需谨慎
        # 4. deleted
        # 删除指定的配置
        # 如果不指定具体配置，则删除该功能的所有配置
        # 适用场景：想要删除特定配置时
```

## 2.3 执行结果

```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook basic.yaml 

PLAY [配置C8Kv1路由器] ***********************************************************************************************************************************************************************************

TASK [配置接口IP地址] ************************************************************************************************************************************************************************************
changed: [C8Kv1]

TASK [打开接口，做接口描述] ******************************************************************************************************************************************************************************
changed: [C8Kv1]

PLAY RECAP ***********************************************************************************************************************************************************************************************
C8Kv1                      : ok=2    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

## 2.4 执行效果

```
C8Kv1#show run interface g 2
Building configuration...

Current configuration : 203 bytes
!
interface GigabitEthernet2
 description Network Link to Win7
 ip address 137.78.5.254 255.255.255.0
 no ip redirects
 no ip unreachables
 negotiation auto
 no ipv6 redirects
 no ipv6 unreachables
end

C8Kv1#
C8Kv1#show run interface g 3
Building configuration...

Current configuration : 250 bytes
!
interface GigabitEthernet3
 description Network Link to C8Kv2
 ip address 192.168.3.1 255.255.255.0 secondary
 ip address 61.128.1.1 255.255.255.0
 no ip redirects
 no ip unreachables
 negotiation auto
 no ipv6 redirects
 no ipv6 unreachables
end

C8Kv1#
```

# 3 Ansible实现批量配置和备份：给多台路由器、防火墙，配置复杂配置（final_1_mass_config.yaml）
## 3.1 文件清单

1、配置文件清单
ansible.cfg     ansible配置文件
hosts.yaml     yaml格式的主机清单
hosts              一般格式的主机清单
group_vars    组变量目录
	ASAs
	C8Kv

2、业务文件清单
customer_config.yaml         自定义配置
final_1_mass_config.yaml    剧本代码

## 3.2 自定义配置

customer_config.yaml
```yaml
C8Kv:
  SNMP:
    location: BJQYT
    contact: cq_bomb
    ro_community: qytangro
    rw_community: qytangrw
  C8Kv1:
    interfaces:
      - ip: 137.78.5.254/24
        port: GigabitEthernet2
        state: true
      - ip: 61.128.1.254/24
        port: GigabitEthernet3
        state: true
    ospf:
      router_id: 1.1.1.1
      networks:
        - network: 137.78.5.0
          mask: 0.0.0.255
          area: 0
        - network: 61.128.1.0
          mask: 0.0.0.255
          area: 0
        # - network: 202.100.2.0
        #   mask: 0.0.0.255
        #   area: 0
  c8kv2.qytopensource.com:
    interfaces:
      - ip: 61.128.1.1/24
        port: GigabitEthernet2
        state: true
      - ip: 202.100.1.1/24
        port: GigabitEthernet3
        state: true
    ospf:
      router_id: 2.2.2.2
      networks:
        - network: 61.128.1.0
          mask: 0.0.0.255
          area: 0
        - network: 202.100.1.0
          mask: 0.0.0.255
          area: 0

ASAs:
  ASA:
    asa_ifs:
      - ip: 202.100.1.254
        mask: 255.255.255.0
        nameif: Outside
        port: GigabitEthernet0/0
      - ip: 10.1.1.254
        mask: 255.255.255.0
        nameif: Inside
        port: GigabitEthernet0/1
    asa_nat_hosts:
      - dst_host: 202.100.1.100
        dst_if: Outside
        dst_port: 80
        host_name: NGINX
        protocol: tcp
        src_host: 10.1.1.100
        src_if: Inside
        src_port: 80
```

## 3.3 剧本代码

```yaml
---
- name: 配置C8Kv路由器
  hosts: C8Kv  # 定义要操作的主机组，这里是C8Kv路由器组
  gather_facts: false  # 不收集主机的事实信息，加快执行速度
  # 跳过Ansible收集目标主机详细信息的过程（如操作系统、IP地址、硬件等）
  # 显著减少playbook执行时间，特别是在网络设备上
  # 减少与设备的通信量和SSH连接次数
  # 避免对网络设备执行可能不兼容的信息收集操作
  # 对网络设备（如Cisco ASA和路由器）特别有益，因为网络设备不像服务器那样有标准化的系统信息，!!!
  # facts收集会导致额外的连接开销甚至可能出错。在大规模部署中可以节省大量时间。
  connection: network_cli  # 使用网络设备的CLI方式进行连接
  # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~性能提升方案~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
  serial: "100%"  # 表示Ansible会并行处理100%的主机（即所有主机同时配置）
  # pip3.11 install mitogen
  # ======在ansible.cfg中添加======
  # strategy_plugins = /usr/local/lib/python3.11/site-packages/ansible_mitogen/plugins/strategy
  # strategy = mitogen_linear
  # ======测试mitogen_linear策略是否有效 ======
  # time ansible-playbook -vvv final_1_mass_config.yaml | grep mitogen
  # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~性能提升方案~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
  vars_files:
    - customer_config.yaml  # 导入包含配置数据的YAML文件

  tasks:  # 定义要执行的任务列表
    - name: 确保本地输出目录存在
      ansible.builtin.file:
        path: "{{ item }}"
        state: directory
        mode: '0755'
      loop:
        - ./output
        - ./backup
        - ./db
      delegate_to: localhost
      run_once: true

    - name: 配置C8Kv路由器的接口  # 任务名字
      cisco.ios.ios_l3_interfaces:  # 使用ios_l3_interfaces模块来配置三层接口
        config:  # 开始定义配置
          - name: "{{ interface.port }}"  # 配置接口的名字
            ipv4:  # 配置接口的IPv4地址
              - address: "{{ interface.ip }}"  # 接口的IP地址和子网掩码
      loop: "{{ C8Kv[inventory_hostname].interfaces }}"  # 从YAML文件中读取当前主机的接口配置信息
      loop_control:
        loop_var: interface

    - name: 启动C8Kv路由器的接口  # 任务名字
      cisco.ios.ios_interfaces:  # 使用ios_interfaces模块来配置接口
        config:  # 开始定义配置
          - name: "{{ interface.port }}"  # 配置接口的名字
            enabled: "{{ interface.state }}"  # 设置接口为启用状态（即 no shutdown）
      loop: "{{ C8Kv[inventory_hostname].interfaces }}"  # 从YAML文件中读取当前主机的接口配置信息
      loop_control:
        loop_var: interface

    # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~配置OSPF, 使用replaced替换指定OSPF进程配置~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    - name: 准备OSPF网络数据
      ansible.builtin.set_fact:
        ospf_networks: []

    - name: 构建网络列表数据
      ansible.builtin.set_fact:
        ospf_networks: "{{ ospf_networks + [{'address': net.network, 'wildcard_bits': net.mask, 'area': net.area}] }}"
      loop: "{{ C8Kv[inventory_hostname].ospf.networks }}"
      loop_control:
        loop_var: net

    - name: 配置C8Kv路由器的OSPF  # 任务名字
      cisco.ios.ios_ospfv2:
        config:
          processes:
            - process_id: 1
              router_id: "{{ C8Kv[inventory_hostname].ospf.router_id }}"
              network: "{{ ospf_networks }}"
        state: replaced
    # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~配置OSPF, 使用replaced替换指定OSPF进程配置~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    - name: 配置C8Kv的SNMP  # 任务名字
      cisco.ios.ios_snmp_server:  # 模块名字
        config:
          location: "{{ C8Kv.SNMP.location }}"  # 配置地点
          contact: "{{ C8Kv.SNMP.contact }}"  # 配置联系人
          communities:  # 配置COMMUNITY
            - name: "{{ C8Kv.SNMP.ro_community }}"  # COMMUNITY名字
              ro: true  # 只读
            - name: "{{ C8Kv.SNMP.rw_community }}"  # COMMUNITY名字
              rw: true  # 读写

    - name: Save your show command to register  # 保存show的命令
      cisco.ios.ios_command:
        commands: 'show ip interface brief'
      register: output_show_ip_interface_brief

    - name: Copy output to file  # 把输出结果保存到文件
      ansible.builtin.copy:
        content: "{{ output_show_ip_interface_brief.stdout[0] }}\n"
        dest: ./output/{{ inventory_hostname }}_show_ip_interface_brief.txt
        mode: '0644'
      delegate_to: localhost
    # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~SQLite数据库保存~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    - name: 创建SQLite脚本
      ansible.builtin.copy:
        dest: /tmp/db_script.py
        mode: '0755'
        content: |
          #!/usr/bin/env python3
          import sqlite3,datetime,sys,json, urllib.parse
          conn=sqlite3.connect('./db/network_data.db')
          c=conn.cursor()
          c.execute('''CREATE TABLE IF NOT EXISTS device_outputs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hostname TEXT,command TEXT,output TEXT,
            collected_time TIMESTAMP)''')
          output_text = urllib.parse.unquote(sys.argv[3])
          output_data = json.loads(output_text)
          output_str = '\n'.join(output_data) if isinstance(output_data, list) else str(output_data)
          query = 'INSERT INTO device_outputs(hostname,command,output,collected_time) VALUES(?,?,?,?)'
          params = (sys.argv[1],sys.argv[2],output_str,datetime.datetime.now())
          c.execute(query, params)
          conn.commit()
          conn.close()
          print('数据已保存到SQLite3数据库')
      delegate_to: localhost

    - name: 执行SQLite数据库保存
      ansible.builtin.command: >
        python3 /tmp/db_script.py
        "{{ inventory_hostname }}"
        "show ip interface brief"
        "{{ output_show_ip_interface_brief.stdout | to_json | urlencode }}"
      args:
        creates: ./db/.{{ inventory_hostname }}_inserted.flag
      delegate_to: localhost
      throttle: 1
    # ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~SQLite数据库保存~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    - name: SAVE C8KvS CONFIG  # 任务名字
      cisco.ios.ios_config:  # 模块名字
        backup: true  # 是否备份
        backup_options:
          dir_path: ./backup
        save_when: modified  # 当配置修改就保存配置

- name: 配置ASA防火墙
  hosts: ASA  # playbook操作的设备
  gather_facts: false  # 并不收集这些主机的信息
  connection: network_cli
  vars_files:
    - customer_config.yaml  # 导入配置信息文件

  tasks:
    - name: 确保本地备份目录存在
      ansible.builtin.file:
        path: ./backup
        state: directory
        mode: '0755'
      delegate_to: localhost
      run_once: true

    - name: 配置ASA防火墙的接口  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - ip address {{ interface.ip }} {{ interface.mask }}  # 配置IP地址
          - nameif {{ interface.nameif }}  # 配置nameif
          - no shutdown  # 打开接口
        parents: interface {{ interface.port }}  # 进入特定接口的接口配置模式
      loop: "{{ ASAs[inventory_hostname].asa_ifs }}"  # 导入asa_ifs这个部分的配置内容
      loop_control:
        loop_var: interface

    - name: 配置ASA防火墙的默认路由  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - route outside 0 0 202.100.1.1  # 配置默认路由

    - name: 配置ASA防火墙的静态PAT转换  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - host {{ nat.src_host }}  # object的主机IP地址
          # 配置Static PAT转换
          - nat ({{ nat.src_if }},{{ nat.dst_if }}) static {{ nat.dst_host }} service {{ nat.protocol }} {{ nat.src_port }} {{ nat.dst_port }}
        parents: object network {{ nat.host_name }}  # 创建network类型的object
      loop: "{{ ASAs[inventory_hostname].asa_nat_hosts }}"  # 导入asa_nat_hosts这个部分的配置内容
      loop_control:
        loop_var: nat

    - name: 准备ASA防火墙的ACL列表
      ansible.builtin.set_fact:
        asa_acl_lines: []

    - name: 构建ASA防火墙的ACL列表
      ansible.builtin.set_fact:
        # 每次循环生成一条ACE，并追加到asa_acl_lines列表中，最后统一下发ACL配置
        asa_acl_lines: >-
          {{
            asa_acl_lines | default([])
            + [
              'access-list outside_control extended permit '
              ~ acl.protocol
              ~ ' any object '
              ~ acl.host_name
              ~ ' eq '
              ~ acl.src_port
            ]
          }}
      loop: "{{ ASAs[inventory_hostname].asa_nat_hosts }}"  # 导入asa_nat_hosts这个部分的配置内容
      loop_control:
        loop_var: acl

    - name: 配置ASA防火墙的ACL  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines: "{{ asa_acl_lines }}"
        before: clear configure access-list  # 清除之前配置的ACL

    - name: 配置ASA防火墙的访问控制组  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - access-group outside_control in interface Outside  # 配置access-group

    - name: 配置ASA防火墙的SNMP  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - snmp-server host MGMT 10.10.1.205 community qytangro version 2c  # 访问控制策略
          - snmp-server location BJQYT  # 配置地点
          - snmp-server contact cq_bomb  # 配置联系人
          - snmp-server community qytangro  # 配置只读COMMUNITY(ASA只支持只读)

    - name: 配置ASA防火墙的Syslog  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        lines:
          - logging enable  # 激活日志
          - logging trap debugging  # 发送所有日志到Syslog服务器
          - logging host MGMT 10.10.1.205  # Syslog服务器位于MGMT接口,地址为10.10.1.205

    - name: 保存ASA防火墙的配置  # 任务名字
      cisco.asa.asa_config:  # 模块名字
        backup: true  # 是否备份
        backup_options:
          dir_path: ./backup
        save_when: modified  # 当配置修改就保存配置
```

## 3.4 执行结果

```
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook final_1_mass_config.yaml 

PLAY [配置C8Kv路由器] ************************************************************************************************************************************************************************************

TASK [确保本地输出目录存在] ******************************************************************************************************************************************************************************
ok: [C8Kv1 -> localhost] => (item=./output)
ok: [C8Kv1 -> localhost] => (item=./backup)
ok: [C8Kv1 -> localhost] => (item=./db)

TASK [配置C8Kv路由器的接口] ******************************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3', 'state': True})
changed: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2', 'state': True})
changed: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3', 'state': True})

TASK [启动C8Kv路由器的接口] ******************************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3', 'state': True})
changed: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2', 'state': True})
changed: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3', 'state': True})

TASK [准备OSPF网络数据] **********************************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [构建网络列表数据] **********************************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'network': '137.78.5.0', 'mask': '0.0.0.255', 'area': 0})
ok: [C8Kv1] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '202.100.1.0', 'mask': '0.0.0.255', 'area': 0})

TASK [配置C8Kv路由器的OSPF] ******************************************************************************************************************************************************************************
ok: [C8Kv1]
changed: [c8kv2.qytopensource.com]

TASK [配置C8Kv的SNMP] ************************************************************************************************************************************************************************************
ok: [C8Kv1]
changed: [c8kv2.qytopensource.com]

TASK [Save your show command to register] ****************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [Copy output to file] *******************************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com -> localhost]
changed: [C8Kv1 -> localhost]

TASK [创建SQLite脚本] ************************************************************************************************************************************************************************************
ok: [C8Kv1 -> localhost]
ok: [c8kv2.qytopensource.com -> localhost]

TASK [执行SQLite数据库保存] ******************************************************************************************************************************************************************************
changed: [C8Kv1 -> localhost]
changed: [c8kv2.qytopensource.com -> localhost]

TASK [SAVE C8KvS CONFIG] *********************************************************************************************************************************************************************************
changed: [C8Kv1]
changed: [c8kv2.qytopensource.com]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [确保本地备份目录存在] ******************************************************************************************************************************************************************************
ok: [ASA -> localhost]

TASK [配置ASA防火墙的接口] *******************************************************************************************************************************************************************************
changed: [ASA] => (item={'ip': '202.100.1.254', 'mask': '255.255.255.0', 'nameif': 'Outside', 'port': 'GigabitEthernet0/0'})
changed: [ASA] => (item={'ip': '10.1.1.254', 'mask': '255.255.255.0', 'nameif': 'Inside', 'port': 'GigabitEthernet0/1'})

TASK [配置ASA防火墙的默认路由] ***************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的静态PAT转换] ************************************************************************************************************************************************************************
changed: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [准备ASA防火墙的ACL列表] ****************************************************************************************************************************************************************************
ok: [ASA]

TASK [构建ASA防火墙的ACL列表] ****************************************************************************************************************************************************************************
ok: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [配置ASA防火墙的ACL] ********************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的访问控制组] *************************************************************************************************************************************************************************
ok: [ASA]

TASK [配置ASA防火墙的SNMP] *******************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的Syslog] *****************************************************************************************************************************************************************************
ok: [ASA]

TASK [保存ASA防火墙的配置] *******************************************************************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=11   changed=6    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
C8Kv1                      : ok=12   changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=11   changed=7    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

## 3.5 执行效果

路由器、ASA正常配置。

# 4 Ansible检查配置变更，并邮件通知：final_2_config_diff_mail.yaml
## 4.1 文件清单

1、配置文件清单
ansible.cfg     ansible配置文件
hosts.yaml     yaml格式的主机清单
hosts              一般格式的主机清单
group_vars    组变量目录
	ASAs
	C8Kv

2、业务文件清单
backup/C8Kv1.cfg                         C8Kv1原始配置文件
c8kv2.qytopensource.com.cfg      c8kv2.qytopensource.com原始配置文件
mail_creds.yaml                             发邮件的账号凭证
final_2_config_diff_mail.yaml         剧本代码

## 4.2 准备工作

1、制作原始配置文件
```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/backup
cp C8Kv1_config.2026-10-25@20:31:17 C8Kv1.cfg
cp c8kv2.qytopensource.com_config.2026-10-25@20:31:17 c8kv2.qytopensource.com.cfg
```

## 4.3 剧本代码

```yaml
---
- name: 检查配置变更并发送邮件通知
  hosts: C8Kv
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli
  strategy: linear  # 确保使用线性策略以保证run_once行为一致
  vars_files:
    - mail_creds.yaml  # 导入邮件账号

  tasks:
    - name: Check config change  # 任务名字
      cisco.ios.ios_config:  # 模块名字
        diff_against: intended  # 检查配置修改
        # 之前备份的配置文件
        intended_config: "{{ lookup('file', 'backup/' + inventory_hostname + '.cfg') }}"
      register: config_change
      notify: Send config change notification


  handlers:
    - name: Send config change notification
      community.general.mail:  # 模块名字
        host: smtp.qq.com  # 邮件SMTP服务器地址
        port: 465  # 邮件SMTP服务器端口号
        username: "{{ mail }}"  # 登录邮件服务器用户名
        password: "{{ mailpass }}"  # 登录邮件服务器密码
        to: gaoyu2014@163.com  # 收件者
        from: 993242016@qq.com  # 发件者
        subject: "[重要] 网络设备配置变更通知"  # 主题
        subtype: html  # 使用HTML格式
        body: |
          <html>
          <head>
            <style>
              body {font-family: "Microsoft YaHei", Arial, sans-serif; line-height: 1.5; background-color: #f9f9f9;}
              .header {
                background-color: #2196F3; color: white; padding: 12px;
                text-align: center; border-radius: 5px 5px 0 0;
                box-shadow: 0 2px 5px rgba(0,0,0,0.1);
              }
              .content {margin: 20px;}
              .device {font-weight: bold; color: #E91E63; font-size: 1.1em;}
              .container {
                max-width: 800px; margin: 0 auto; background-color: white;
                border-radius: 5px; box-shadow: 0 2px 10px rgba(0,0,0,0.1);
              }
              .footer {
                background-color: #f5f5f5; color: #757575; padding: 10px;
                text-align: center; font-size: 0.9em; border-radius: 0 0 5px 5px;
                border-top: 1px solid #eee;
              }
              .changed {background-color: #FFF9C4; padding: 10px; border-left: 4px solid #FFC107; margin: 15px 0; border-radius: 0 5px 5px 0;}
            </style>
          </head>
          <body>
            <div class="container">
              <div class="header">
                <h2>网络设备配置变更通知</h2>
              </div>
              <div class="content">
                <p>尊敬的管理员：</p>
                <div class="changed">
                  <p>检测到以下设备的配置已变更：</p>
                  <p><span class="device">{{ inventory_hostname }}</span></p>
                </div>
                <p>请及时检查此变更是否为授权操作。如有疑问，请立即与网络管理团队联系。</p>
              </div>
              <div class="footer">
                此邮件由 Ansible 自动生成，请勿直接回复。
              </div>
            </div>
          </body>
          </html>
      delegate_to: localhost
      run_once: false  # 每个主机都单独发送邮件
```

## 4.4 执行结果
### 4.4.1 C8Kv1配置无变化

1、剧本执行结果
```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook final_2_config_diff_mail.yaml --diff

PLAY [检查配置变更并发送邮件通知] ************************************************************************************************************************************************************************

TASK [Check config change] *******************************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

PLAY RECAP ***********************************************************************************************************************************************************************************************
C8Kv1                      : ok=1    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=1    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

### 4.4.2 C8Kv1配置变化，修改主机名

1、C8Kv1配置变化，修改主机名
```
conf t
hostname AAA  
```

2、剧本执行结果
```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook final_2_config_diff_mail.yaml --diff

PLAY [检查配置变更并发送邮件通知] ************************************************************************************************************************************************************************

TASK [Check config change] *******************************************************************************************************************************************************************************
--- before
+++ after
@@ -5,7 +5,7 @@
 platform qfp utilization monitor load 80
 platform punt-keepalive disable-kernel-core
 platform console virtual
-hostname AAA
+hostname C8Kv1
 boot-start-marker
 boot-end-marker
 no aaa new-model

changed: [C8Kv1]
ok: [c8kv2.qytopensource.com]

RUNNING HANDLER [Send config change notification] ********************************************************************************************************************************************************
ok: [C8Kv1 -> localhost]

PLAY RECAP ***********************************************************************************************************************************************************************************************
C8Kv1                      : ok=2    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=1    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

## 4.5 执行效果
### 4.5.1 C8Kv1配置无变化

无邮件通知。

### 4.5.2 C8Kv1配置变化，修改主机名

![[Pasted image 20261025211433.png]]

# 5 ansible-vault
## 5.1 基本介绍

`ansible-vault` 是 Ansible 内置的**敏感数据加密工具**，直译可理解为「Ansible 保险库」，专门用于对 Ansible 项目中的配置文件、变量文件进行加密保护，避免设备密码、认证密钥、账号信息等敏感数据以明文形式暴露在 Playbook、主机清单或变量文件中，是生产环境自动化运维的必备安全组件。

## 5.2 创建ansible-vault

1、创建ansible-vault
```
ansible-vault create vault-hosts.yaml
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-vault create vault-hosts.yaml
New Vault password: Cisc0123
Confirm New Vault password: Cisc0123
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

2、将主机信息hosts.yaml，所有内容，填入其中vault-hosts.yaml

3、vault-hosts.yaml文件已经加密
![[Pasted image 20261026093819.png]]

## 5.3 执行剧本
### 5.3.1 手动输入加密密码

1、执行剧本
指定主机清单，手动输入加密的密码。
```
ansible-playbook final_1_mass_config.yaml -i vault-hosts.yaml --ask-vault-pass
Vault password: Cisc0123
```

### 5.3.2 文件输入加密密码

1、执行剧本
指定主机清单，文件输入加密的密码。
```
ansible-playbook final_1_mass_config.yaml -i vault-hosts.yaml --vault-password-file password.txt
```

2、password.txt
```
Cisc0123
```

## 5.4 执行效果

```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook final_1_mass_config.yaml -i vault-hosts.yaml --ask-vault-pass
Vault password: 

PLAY [配置C8Kv路由器] ************************************************************************************************************************************************************************************

TASK [确保本地输出目录存在] ******************************************************************************************************************************************************************************
ok: [C8Kv1 -> localhost] => (item=./output)
ok: [C8Kv1 -> localhost] => (item=./backup)
ok: [C8Kv1 -> localhost] => (item=./db)

TASK [配置C8Kv路由器的接口] ******************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3', 'state': True})
ok: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3', 'state': True})

TASK [启动C8Kv路由器的接口] ******************************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2', 'state': True})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3', 'state': True})
ok: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3', 'state': True})

TASK [准备OSPF网络数据] **********************************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [构建网络列表数据] **********************************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'network': '137.78.5.0', 'mask': '0.0.0.255', 'area': 0})
ok: [C8Kv1] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '202.100.1.0', 'mask': '0.0.0.255', 'area': 0})

TASK [配置C8Kv路由器的OSPF] ******************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]
changed: [C8Kv1]

TASK [配置C8Kv的SNMP] ************************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]
ok: [C8Kv1]

TASK [Save your show command to register] ****************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [Copy output to file] *******************************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com -> localhost]
changed: [C8Kv1 -> localhost]

TASK [创建SQLite脚本] ************************************************************************************************************************************************************************************
ok: [C8Kv1 -> localhost]
ok: [c8kv2.qytopensource.com -> localhost]

TASK [执行SQLite数据库保存] ******************************************************************************************************************************************************************************
changed: [C8Kv1 -> localhost]
changed: [c8kv2.qytopensource.com -> localhost]

TASK [SAVE C8KvS CONFIG] *********************************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com]
changed: [C8Kv1]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [确保本地备份目录存在] ******************************************************************************************************************************************************************************
ok: [ASA -> localhost]

TASK [配置ASA防火墙的接口] *******************************************************************************************************************************************************************************
changed: [ASA] => (item={'ip': '202.100.1.254', 'mask': '255.255.255.0', 'nameif': 'Outside', 'port': 'GigabitEthernet0/0'})
changed: [ASA] => (item={'ip': '10.1.1.254', 'mask': '255.255.255.0', 'nameif': 'Inside', 'port': 'GigabitEthernet0/1'})

TASK [配置ASA防火墙的默认路由] ***************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的静态PAT转换] ************************************************************************************************************************************************************************
changed: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [准备ASA防火墙的ACL列表] ****************************************************************************************************************************************************************************
ok: [ASA]

TASK [构建ASA防火墙的ACL列表] ****************************************************************************************************************************************************************************
ok: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [配置ASA防火墙的ACL] ********************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的访问控制组] *************************************************************************************************************************************************************************
ok: [ASA]

TASK [配置ASA防火墙的SNMP] *******************************************************************************************************************************************************************************
changed: [ASA]

TASK [配置ASA防火墙的Syslog] *****************************************************************************************************************************************************************************
ok: [ASA]

TASK [保存ASA防火墙的配置] *******************************************************************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=11   changed=6    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
C8Kv1                      : ok=12   changed=4    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=11   changed=3    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

# 6 Ansible Galaxy
## 6.1 基本介绍

1、ansible-galaxy定位
`ansible-galaxy` 是 Ansible 官方提供的**生态资源共享平台 + 配套命令行工具**，字面可译为「Ansible 星系」，是 Ansible 生态的核心资源分发渠道。 它包含两层含义：
1. **在线平台**：Ansible Galaxy 官方公共仓库，是全球开发者、厂商共享自动化资源的社区平台
2. **本地工具**：`ansible-galaxy` 命令行工具，用于下载、安装、管理仓库中的共享资源，是本地环境的资源管理入口

它是 Ansible 官方的社区共享生态平台，核心价值是降低自动化项目的启动门槛，避免从零开发运维脚本，通过复用社区与厂商的成熟资源快速落地自动化能力。

| 英文原文                                                                                                               | 中文翻译                                                      |
| ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------- |
| Jump-start your automation project with great content from the Ansible community [Ansible 社区].                     | 借助 Ansible 社区的优质资源，快速启动你的自动化项目。                           |
| Galaxy provides pre-packaged units of work known to Ansible as roles and collections.                              | Galaxy 提供 Ansible 体系下预打包的工作单元，即角色（roles）与集合（collections）。 |
| Content from roles and collections can be referenced in Ansible PlayBooks and immediately put to work.             | 角色与集合中的内容可直接在 Ansible 剧本（PlayBooks）中引用，开箱即可投入使用。          |
| You'll find content for provisioning infrastructure, deploying applications, and all of the tasks you do everyday. | 你可以在其中找到用于基础设施交付、应用部署，以及各类日常运维任务的自动化资源。                   |

## 6.2 核心共享资源类型

对应 Ansible 的技术演进，Galaxy 上的共享资源分为两代，和课程前文的知识点直接关联：

|资源类型|定位说明|典型适用场景|
|---|---|---|
|Roles（角色）|早期的共享单元，将一组剧本、变量、模板打包成可复用的标准化角色|单一运维场景复用，比如服务安装、系统基线配置|
|Collections（集合）|当前主流的共享单元，完整打包模块、插件、角色、剧本等全套资源，是厂商官方适配的标准交付形式|全品类设备适配，比如思科、华为等网络设备的全套自动化能力|
> 关联前文知识点：课程中提到的 `cisco.ios`、`cisco.asa` 等网络模块集合，都是以 Collection 的形式在 Ansible Galaxy 上发布，通过 `ansible-galaxy` 命令安装后才可使用。

## 6.3 在线平台
### 6.3.1 开发支持

1、在线平台（社区）提供开发支持
https://galaxy.ansible.com/ui/

### 6.3.2 社区的playbook
#### 6.3.2.1 增加配置

1、playbook剧本
playbook_galaxy_cisco_ios_test.yaml
```yaml
- name: 配置思科交换机
  hosts: c8kv2.qytopensource.com  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  tasks:  # 开始任务
    - name: 配置接口
      cisco.ios.ios_l3_interfaces:
        config:
          - name: GigabitEthernet2
            ipv4:
              - address: 61.128.1.2/24
    - name: 配置OSPFv2
      cisco.ios.ios_ospfv2:
        config:
          processes:
            - process_id: 1
              router_id: 2.2.2.2
              network:
                - address: 61.128.1.0
                  wildcard_bits: 0.0.0.255
                  area: 0
                - address: 202.100.1.0
                  wildcard_bits: 0.0.0.255
                  area: 0
              default_information:
                originate: true
        state: overridden

- name: 配置ASA防火墙
  hosts: ASA  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  tasks:
    - name: Merge the provided configuration with the existing running configuration
      register: result
      cisco.asa.asa_acls:
        config:
          acls:
            - name: test_global_access
              acl_type: extended
              aces:
                - grant: deny
                  line: 1
                  protocol: tcp
                  protocol_options:
                    tcp: true
                  source:
                    address: 192.0.2.0
                    netmask: 255.255.255.0
                  destination:
                    address: 192.0.3.0
                    netmask: 255.255.255.0
                    port_protocol:
                      eq: www
                  log: default
                - grant: permit
                  line: 2
                  protocol: tcp
                  protocol_options:
                    tcp: true
                  source:
                    address: 192.0.1.0
                    netmask: 255.255.255.0
                  destination:
                    address: 192.0.5.0
                    netmask: 255.255.255.0
                    port_protocol:
                      eq: www
                  log: default
            - name: test_R1_traffic
              acl_type: extended
              aces:
                - grant: deny
                  line: 1
                  protocol_options:
                    tcp: true
                  source:
                    address: 2001:db8:0:3::/64
                    port_protocol:
                      eq: www
                  destination:
                    address: 2001:fc8:0:4::/64
                    port_protocol:
                      eq: telnet
                  inactive: true
        state: replaced
```

2、执行结果
```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook playbook_galaxy_cisco_ios_test.yaml 

PLAY [配置思科交换机] ************************************************************************************************************************************************************************************

TASK [配置接口] ******************************************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com]

TASK [配置OSPFv2] ****************************************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [Merge the provided configuration with the existing running configuration] **************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=1    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=2    changed=2    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook playbook_galaxy_cisco_ios_test.yaml 

PLAY [配置思科交换机] ************************************************************************************************************************************************************************************

TASK [配置接口] ******************************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]

TASK [配置OSPFv2] ****************************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [Merge the provided configuration with the existing running configuration] **************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=1    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=2    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

3、ASA查看命令
```cisco
ASA# show run access-list test_global_access
access-list test_global_access extended deny tcp 192.0.2.0 255.255.255.0 192.0.3.0 255.255.255.0 eq www log default 
access-list test_global_access extended permit tcp 192.0.1.0 255.255.255.0 192.0.5.0 255.255.255.0 eq www log default 
ASA# 
```

#### 6.3.2.2 删除配置

1、playbook剧本
```yaml
- name: 配置思科交换机
  hosts: c8kv2.qytopensource.com  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  tasks:  # 开始任务
    - name: 配置接口
      cisco.ios.ios_l3_interfaces:
        config:
          - name: GigabitEthernet2
            ipv4:
              - address: 61.128.1.2/24
    - name: 配置OSPFv2
      cisco.ios.ios_ospfv2:
        config:
          processes:
            - process_id: 1
              router_id: 2.2.2.2
              network:
                - address: 61.128.1.0
                  wildcard_bits: 0.0.0.255
                  area: 0
                - address: 202.100.1.0
                  wildcard_bits: 0.0.0.255
                  area: 0
              default_information:
                originate: true
        state: overridden

- name: 配置ASA防火墙
  hosts: ASA  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  tasks:
    - name: Merge the provided configuration with the existing running configuration
      register: result
      cisco.asa.asa_acls:
        config:
          acls:
            - name: test_global_access
              acl_type: extended
              aces:
                - grant: deny
                  line: 1
                  protocol: tcp
                  protocol_options:
                    tcp: true
                  source:
                    address: 192.0.2.0
                    netmask: 255.255.255.0
                  destination:
                    address: 192.0.3.0
                    netmask: 255.255.255.0
                    port_protocol:
                      eq: www
                  log: default
                # - grant: permit
                #   line: 2
                #   protocol: tcp
                #   protocol_options:
                #     tcp: true
                #   source:
                #     address: 192.0.1.0
                #     netmask: 255.255.255.0
                #   destination:
                #     address: 192.0.5.0
                #     netmask: 255.255.255.0
                #     port_protocol:
                #       eq: www
                #   log: default
            - name: test_R1_traffic
              acl_type: extended
              aces:
                - grant: deny
                  line: 1
                  protocol_options:
                    tcp: true
                  source:
                    address: 2001:db8:0:3::/64
                    port_protocol:
                      eq: www
                  destination:
                    address: 2001:fc8:0:4::/64
                    port_protocol:
                      eq: telnet
                  inactive: true
        state: replaced
```

2、执行结果
```shell
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook playbook_galaxy_cisco_ios_test.yaml 

PLAY [配置思科交换机] ************************************************************************************************************************************************************************************

TASK [配置接口] ******************************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]

TASK [配置OSPFv2] ****************************************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [Merge the provided configuration with the existing running configuration] **************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=1    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=2    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

3、ASA查看命令
```
ASA# show run access-list test_global_access
access-list test_global_access extended deny tcp 192.0.2.0 255.255.255.0 192.0.3.0 255.255.255.0 eq www log default 
ASA#
```

## 6.4 本地工具

1、安装本地工具
例如：安装网络设备 Collection 模块
```shell
ansible-galaxy collection install \
  ansible.netcommon:8.5.2 \
  cisco.ios:11.4.1 \
  cisco.asa:6.1.0 \
  community.general:11.4.7
```

# 7 Ansible Role
## 7.1 基本介绍
### 7.1.1 Role（角色）

1、Role（角色）
- Role（角色）是 Ansible 中**标准化的自动化内容组织与复用单元**，它将一组业务相关的任务、变量、文件、模板等资源，按照官方约定的固定目录结构分层封装，实现「一次编写、多处调用、跨项目复用」，是 Ansible 从简单脚本化走向工程化的核心机制。
- 通俗理解：如果把单个 Playbook 比作一个一次性脚本，Role 就是封装好的「通用功能组件」，把重复的运维逻辑打包，需要时直接传入参数调用即可，不用重复编写代码。

### 7.1.2 Ansible实现层次化的组织结构

https://docs.rockylinux.org/books/learning_ansible/04-ansible-galaxy

### 7.1.3 角色标准目录结构（tree 命令输出）

```
router_role/          # 角色根目录
├── README.md         # 角色说明文档
├── defaults/         # 默认变量目录
│   └── main.yml      # 默认变量入口文件
├── files/            # 静态文件目录
├── handlers/         # 触发器任务目录
│   └── main.yml      # 触发器任务入口文件
├── meta/             # 角色元数据目录
│   └── main.yml      # 元数据入口文件（作者、版本、依赖等）
├── tasks/            # 核心任务目录
│   └── main.yml      # 任务执行入口文件
├── templates/        # Jinja2模板文件目录
├── tests/            # 测试用例目录
│   ├── inventory     # 测试用主机清单
│   └── test.yml      # 测试用剧本
└── vars/             # 角色内部变量目录
    └── main.yml      # 内部变量入口文件
```

## 7.2 构建标准role目录和文件夹（创建role的骨架）

1、构建标准role目录和文件夹
```
ansible-galaxy role init abc_role
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-galaxy role init abc_role
- Role abc_role was created successfully
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```

2、查看构建的标准role目录和文件夹
![[Pasted image 20261026104921.png]]

## 7.3 Ansible Role示例
### 7.3.1 asa_role

1、将上述写到1个playbook的tasks任务，分散写入到tasks目录下，每个yaml就是1个tasks任务。
![[Pasted image 20261026110331.png]]

### 7.3.2 router_role

1、将上述写到1个playbook的tasks任务，分散写入到tasks目录下，每个yaml就是1个tasks任务。
但是也可以写在1个yaml。
![[Pasted image 20261026110455.png]]

### 7.3.3 ansible_role_test.yaml
#### 7.3.3.1 角色代码总入口

ansible_role_test.yaml
```yaml
---
- name: 配置C8K路由器
  hosts: C8Kv  # playbook操作的设备
  gather_facts: false  # 并不搜集这些主机的信息
  connection: network_cli

  roles:
    - role: router_role

- name: 配置ASA防火墙
  hosts: ASA  # playbook操作的设备
  gather_facts: false  # 并不收集这些主机的信息
  connection: network_cli

  roles:
    - role: asa_role

```

#### 7.3.3.2 执行结果

```
(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# ansible-playbook ansible_role_test.yaml 

PLAY [配置C8K路由器] *************************************************************************************************************************************************************************************

TASK [router_role : 确保本地输出目录存在] ****************************************************************************************************************************************************************
ok: [C8Kv1 -> localhost] => (item=./output)
ok: [C8Kv1 -> localhost] => (item=./backup)

TASK [router_role : 配置C8Kv路由器的接口] ****************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2'})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3'})
changed: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2'})
ok: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3'})

TASK [router_role : 启动C8Kv路由器的接口] ****************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'ip': '137.78.5.254/24', 'port': 'GigabitEthernet2'})
ok: [c8kv2.qytopensource.com] => (item={'ip': '61.128.1.1/24', 'port': 'GigabitEthernet2'})
ok: [c8kv2.qytopensource.com] => (item={'ip': '202.100.1.1/24', 'port': 'GigabitEthernet3'})
ok: [C8Kv1] => (item={'ip': '61.128.1.254/24', 'port': 'GigabitEthernet3'})

TASK [router_role : 准备OSPF网络数据] ********************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [router_role : 构建OSPF网络列表数据] ****************************************************************************************************************************************************************
ok: [C8Kv1] => (item={'network': '137.78.5.0', 'mask': '0.0.0.255', 'area': 0})
ok: [C8Kv1] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '61.128.1.0', 'mask': '0.0.0.255', 'area': 0})
ok: [c8kv2.qytopensource.com] => (item={'network': '202.100.1.0', 'mask': '0.0.0.255', 'area': 0})

TASK [router_role : 配置C8Kv路由器的OSPF] ****************************************************************************************************************************************************************
ok: [C8Kv1]
changed: [c8kv2.qytopensource.com]

TASK [router_role : 配置C8Kv的SNMP] **********************************************************************************************************************************************************************
ok: [c8kv2.qytopensource.com]
ok: [C8Kv1]

TASK [router_role : 保存show的命令] **********************************************************************************************************************************************************************
ok: [C8Kv1]
ok: [c8kv2.qytopensource.com]

TASK [router_role : 把输出结果保存到文件] ****************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com -> localhost]
ok: [C8Kv1 -> localhost]

TASK [router_role : 保存C8Kv的路由器配置] ****************************************************************************************************************************************************************
changed: [c8kv2.qytopensource.com]
changed: [C8Kv1]

PLAY [配置ASA防火墙] *************************************************************************************************************************************************************************************

TASK [asa_role : 确保本地备份目录存在] *******************************************************************************************************************************************************************
ok: [ASA -> localhost]

TASK [asa_role : 配置ASA接口] ****************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_interfaces.yml for ASA

TASK [asa_role : 配置ASA防火墙的接口] ********************************************************************************************************************************************************************
changed: [ASA] => (item={'ip': '202.100.1.254', 'mask': '255.255.255.0', 'nameif': 'Outside', 'port': 'GigabitEthernet0/0'})
changed: [ASA] => (item={'ip': '10.1.1.254', 'mask': '255.255.255.0', 'nameif': 'Inside', 'port': 'GigabitEthernet0/1'})

TASK [asa_role : 配置ASA默认路由] ************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_default_route.yml for ASA

TASK [asa_role : 配置ASA防火墙的默认路由] ****************************************************************************************************************************************************************
changed: [ASA]

TASK [asa_role : 配置静态NAT] ****************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_static_nat.yml for ASA

TASK [asa_role : 配置ASA防火墙的静态PAT转换] *************************************************************************************************************************************************************
changed: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [asa_role : 配置ASA ACL] ****************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_acl.yml for ASA

TASK [asa_role : 准备ASA防火墙的ACL列表] *****************************************************************************************************************************************************************
ok: [ASA]

TASK [asa_role : 构建ASA防火墙的ACL列表] *****************************************************************************************************************************************************************
ok: [ASA] => (item={'dst_host': '202.100.1.100', 'dst_if': 'Outside', 'dst_port': 80, 'host_name': 'NGINX', 'protocol': 'tcp', 'src_host': '10.1.1.100', 'src_if': 'Inside', 'src_port': 80})

TASK [asa_role : 配置ASA防火墙的ACL] *********************************************************************************************************************************************************************
changed: [ASA]

TASK [asa_role : 配置ASA Access Group] *******************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_access_group.yml for ASA

TASK [asa_role : 配置ASA防火墙的访问控制组] **************************************************************************************************************************************************************
ok: [ASA]

TASK [asa_role : 配置ASA SNMP] ***************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_snmp.yml for ASA

TASK [asa_role : 配置ASA防火墙的SNMP] ********************************************************************************************************************************************************************
changed: [ASA]

TASK [asa_role : 配置ASA SYSLOG] *************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/config_asa_syslog.yml for ASA

TASK [asa_role : 配置ASA防火墙的Syslog] ******************************************************************************************************************************************************************
ok: [ASA]

TASK [asa_role : 保存ASA配置] ****************************************************************************************************************************************************************************
included: /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_1_Ansible/asa_role/tasks/save_asa_config.yml for ASA

TASK [asa_role : 保存ASA防火墙的配置] ********************************************************************************************************************************************************************
changed: [ASA]

PLAY RECAP ***********************************************************************************************************************************************************************************************
ASA                        : ok=19   changed=6    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
C8Kv1                      : ok=10   changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   
c8kv2.qytopensource.com    : ok=9    changed=4    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0   

(.venv) [root@rocky-linux-1 open_source_software_1_1_Ansible]# 
```
