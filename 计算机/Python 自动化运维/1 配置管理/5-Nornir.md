---
笔记版本: "1.0"
创建时间: 2026-10-26
修订时间: 2026-10-26
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 Nornir简介
## 1.1 基本介绍

Nornir is an automation framework written in python to be used with python.
Nornir 是一个纯 Python 编写的自动化框架，原生以 Python 语言进行调用与开发。

Most automation frameworks hide the language they are written in by using some cumbersome [笨拙] pseudo-language [伪语言] which usually is almost Turing complete, but lacks tooling to debug and troubleshoot（摆明了骂 ansible）.
绝大多数自动化框架都会封装其底层实现语言，转而使用一套笨拙的自定义伪语言；这类伪语言虽然基本具备图灵完备性，但缺少专业的调试与排障工具（此处直指 Ansible 这类框架的核心痛点）。

Integrating with other systems is also usually quite hard as they usually have complex APIs if any at all.
这类框架与其他系统的集成通常也十分困难，即便提供了 API，接口逻辑也往往非常复杂。

Some of the other common problems of those pseudo-languages is that are usually quite bad at dealing with data and re-usability is limited.
这类伪语言还存在其他普遍问题：数据处理能力普遍较弱，且代码复用能力十分有限。
![[Pasted image 20261026182731.png]]

## 1.2 文件介绍
### 1.2.1 网络设备清单
#### 1.2.1.1 inventory/hosts.yaml

1、填写每一个主机的具体数据
inventory/hosts.yaml
```yaml
c8kv1:
    groups:
        - cisco_ios
    hostname: 192.168.31.11
#    username: admin
#    password: Cisc0123
    data:
        site: beijing
        type: router
        router_id: 1.1.1.1
        ospf_process_id: 1
        interface_list:
            -   interface_name: Loopback0
                ipaddr: 1.1.1.1
                netmask: 255.255.255.255
            -   interface_name: GigabitEthernet2
                ipaddr: 137.78.5.254
                netmask: 255.255.255.0
            -   interface_name: GigabitEthernet3
                ipaddr: 61.128.1.254
                netmask: 255.255.255.0
        ospf_network_list:
            -   network: 137.78.5.0
                wildmask: 0.0.0.255
                area: 0
            -   network: 61.128.1.0
                wildmask: 0.0.0.255
                area: 0

c8kv2:
    groups:
        - cisco_ios
    hostname: 192.168.31.12
    data:
        site: shanghai
        type: router
        router_id: 2.2.2.2
        ospf_process_id: 1
        interface_list:
            -   interface_name: Loopback0
                ipaddr: 2.2.2.2
                netmask: 255.255.255.255
            -   interface_name: GigabitEthernet2
                ipaddr: 61.128.1.1
                netmask: 255.255.255.0
            -   interface_name: GigabitEthernet3
                ipaddr: 202.100.1.1
                netmask: 255.255.255.0
        ospf_network_list:
            -   network: 61.128.1.0
                wildmask: 0.0.0.255
                area: 0
            -   network: 202.100.1.0
                wildmask: 0.0.0.255
                area: 0

asa1:
    groups:
        - cisco_asa
    hostname: 192.168.31.13
    connection_options: #  不同的connection_type相关的参数(与netmiko参数相同)，例如:cisco_asa的secret
        netmiko:
            extras:
                # secret: Cisc0123
                secret:  #  secret密码部分需要提前准备
    data:
        site: beijing
        type: firewall
        interface_list:
            -   interface_name: GigabitEthernet0/0
                ipaddr: 202.100.1.254
                netmask: 255.255.255.0
                nameif: Outside
                security_lvl: 0
            -   interface_name: GigabitEthernet0/1
                ipaddr: 10.1.1.254
                netmask: 255.255.255.0
                nameif: Inside
                security_lvl: 100
        route_list:
            -   dest: 0.0.0.0 0.0.0.0
                next_hop: 202.100.1.1
                output_if: Outside
        object_list:
            -   name: Nginx
                obj_type: network
                network_type: host
                network_value: 10.1.1.100
                protocol: tcp
                src_port: 80
                dst_port: 80
                src_if: Inside
                dst_if: Outside
                nated_address: 202.100.1.100
        snmp_location: BJQYT
        snmp_contact: cq_bomb
        snmp_ro_community: qytangro
        snmp_server_list:
            -   output_if: MGMT
                snmp_server: 10.10.1.205
                community: qytangro
                version: 2c
        logging_enable: true
        logging_trap: debugging
        logging_host_list:
            -   output_if: MGMT
                syslog_server: 10.10.1.205
```

#### 1.2.1.2 inventory/groups.yaml

1、填写一些整个组级别的默认值
inventory/groups.yaml
```yaml
cisco_ios:
#    username: admin
#    password: Cisc0123
    platform: cisco_ios # 完全是netmiko的device_type
    data:
        snmp_location: BJQYT
        snmp_contact: cq_bomb
        snmp_ro_community: qytangro
        snmp_rw_community: qytangrw
        logging_trap_level: debugging
        logging_host_list:
            -   10.10.1.205

cisco_asa:
    platform: cisco_asa

```

#### 1.2.1.3 inventory/defaults.yaml

1、填写一些整个系统级别的默认值
inventory/defaults.yaml
```yaml
#platform: cisco_ios
#username: admin
#password: Cisc0123
```

### 1.2.2 配置文件
#### 1.2.2.1 config.yaml

1、config.yaml
```yaml
---
inventory:
    plugin: SimpleInventory
    options:
        host_file: "inventory/hosts.yaml"
        group_file: "inventory/groups.yaml"
        defaults_file: "inventory/defaults.yaml"
runner:
    plugin: threaded
    options:
        num_workers: 100 # Number of Nornir worker threads that are run at the same time by default
```

# 2 示例代码
## 2.1 nornir清单（nornir_1_inventory.py）

1、nornir清单
nornir_1_inventory.py
```python
# https://nornir.readthedocs.io/en/latest/tutorial/inventory.html
# pip3 install nornir
from nornir import InitNornir
from nornir.core.inventory import Host
from pprint import pprint

nr = InitNornir(config_file="config.yaml")

# 要求的格式
print('-'*50 + '打印Host schema' + '-'*50)
pprint(Host.schema(), indent=4)

# {   'connection_options': {   '$connection_type': {   'extras': {   '$key': '$value'},
#                                                       'hostname': 'str',
#                                                       'password': 'str',
#                                                       'platform': 'str',
#                                                       'port': 'int',
#                                                       'username': 'str'}},
#     'data': {'$key': '$value'},
#     'groups': ['$group_name'],
#     'hostname': 'str',
#     'name': 'str',
#     'password': 'str',
#     'platform': 'str',
#     'port': 'int',
#     'username': 'str'}

# ---------------------上面的格式决定了hosts.yaml的数据格式-------------------------------
# asa1:
#     groups:
#         - cisco_asa
#     hostname: 10.10.1.211
#     connection_options: # enable密码部分需要提前准备
#         netmiko:
#             extras:
#                 secret:
#     data:
#         site: beijing
#         type: firewall
#         interface_list:
#             -   interface_name: GigabitEthernet0/0
#                 ipaddr: 202.100.1.254
#                 netmask: 255.255.255.0
#                 nameif: Outside
#                 security_lvl: 0
#             -   interface_name: GigabitEthernet0/1
#                 ipaddr: 10.1.1.254
#                 netmask: 255.255.255.0
#                 nameif: Inside
#                 security_lvl: 100

print('-'*50 + '打印Hosts' + '-'*50)
# 所有主机
pprint(nr.inventory.hosts)
# # 特定主机
pprint(nr.inventory.hosts['c8kv1'])
print(type(nr.inventory.hosts['c8kv1']))
#
print('-'*50 + '打印Groups' + '-'*50)
# 所有组
pprint(nr.inventory.groups)
# 特定组
pprint(nr.inventory.groups['cisco_ios'])
print(type(nr.inventory.groups['cisco_ios']))

# c8kv1从group获取data
print('-'*50 + '打印c8kv1信息(从group得到信息)' + '-'*50)
c8kv1 = nr.inventory.hosts['c8kv1']
# 类型为 <class 'nornir.core.inventory.Host'>
print(type(c8kv1))
# 可以提取data下所有的key,注意是data下
print(c8kv1.keys())
# 提取键site下的值
print(c8kv1['site'])
# 提取键interface_list下的值
print(c8kv1['interface_list'])

# -------提取顶级的属性--------
print(c8kv1.hostname)
print(c8kv1.platform)
print(c8kv1.groups)

# c8kv2从default获取data
print('-'*50 + '打印c8kv2信息(从default得到信息)' + '-'*50)
c8kv2 = nr.inventory.hosts['c8kv2']
# 类型为 <class 'nornir.core.inventory.Host'>
print(type(c8kv2))
# 可以提取data下所有的key,注意是data下
print(c8kv2.keys())
# 提取键site下的值
print(c8kv2['site'])

# 不同的过滤方案
print('-'*50 + '过滤方案一' + '-'*50)
# 站点为beijing的所有主机
print(nr.filter(site="beijing").inventory.hosts)

print('-'*50 + '过滤方案二' + '-'*50)
# 站点为beijing, 并且类型为router的所有主机
print(nr.filter(site="beijing", type="router").inventory.hosts)

print('-'*50 + '过滤方案三' + '-'*50)
# 站点为beijing, 并且类型为router的所有主机
print(nr.filter(site="beijing").filter(type="router").inventory.hosts)

print('-'*50 + '过滤方案四' + '-'*50)
# 站点为beijing, 并且类型为router的所有主机
filter1 = nr.filter(site="beijing")
filter2 = filter1.filter(type="router")
print(filter2.inventory.hosts)

# 找到组内的设备
print('-'*50 + '查找组内的设备' + '-'*50)
# 组cisco_ios下的所有主机
print(nr.inventory.children_of_group("cisco_ios"))
# {Host: c8kv2, Host: c8kv1}
print(type(nr.inventory.children_of_group("cisco_ios")))
# 返回的是集合
# <class 'set'>

# 提取每一个设备
for host in nr.inventory.children_of_group("cisco_ios"):
    print(type(host))
    print(host)
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_1_inventory.py
--------------------------------------------------打印Host schema--------------------------------------------------
{   'connection_options': {   '$connection_type': {   'extras': {   '$key': '$value'},
                                                      'hostname': 'str',
                                                      'password': 'str',
                                                      'platform': 'str',
                                                      'port': 'int',
                                                      'username': 'str'}},
    'data': {'$key': '$value'},
    'groups': ['$group_name'],
    'hostname': 'str',
    'name': 'str',
    'password': 'str',
    'platform': 'str',
    'port': 'int',
    'username': 'str'}
--------------------------------------------------打印Hosts--------------------------------------------------
{'asa1': Host: asa1, 'c8kv1': Host: c8kv1, 'c8kv2': Host: c8kv2}
Host: c8kv1
<class 'nornir.core.inventory.Host'>
--------------------------------------------------打印Groups--------------------------------------------------
{'cisco_asa': Group: cisco_asa, 'cisco_ios': Group: cisco_ios}
Group: cisco_ios
<class 'nornir.core.inventory.Group'>
--------------------------------------------------打印c8kv1信息(从group得到信息)--------------------------------------------------
<class 'nornir.core.inventory.Host'>
dict_keys(['site', 'type', 'router_id', 'ospf_process_id', 'interface_list', 'ospf_network_list', 'snmp_location', 'snmp_contact', 'snmp_ro_community', 'snmp_rw_community', 'logging_trap_level', 'logging_host_list'])
beijing
[{'interface_name': 'Loopback0', 'ipaddr': '1.1.1.1', 'netmask': '255.255.255.255'}, {'interface_name': 'GigabitEthernet2', 'ipaddr': '137.78.5.254', 'netmask': '255.255.255.0'}, {'interface_name': 'GigabitEthernet3', 'ipaddr': '61.128.1.254', 'netmask': '255.255.255.0'}]
192.168.31.11
cisco_ios
[Group: cisco_ios]
--------------------------------------------------打印c8kv2信息(从default得到信息)--------------------------------------------------
<class 'nornir.core.inventory.Host'>
dict_keys(['site', 'type', 'router_id', 'ospf_process_id', 'interface_list', 'ospf_network_list', 'snmp_location', 'snmp_contact', 'snmp_ro_community', 'snmp_rw_community', 'logging_trap_level', 'logging_host_list'])
shanghai
--------------------------------------------------过滤方案一--------------------------------------------------
{'c8kv1': Host: c8kv1, 'asa1': Host: asa1}
--------------------------------------------------过滤方案二--------------------------------------------------
{'c8kv1': Host: c8kv1}
--------------------------------------------------过滤方案三--------------------------------------------------
{'c8kv1': Host: c8kv1}
--------------------------------------------------过滤方案四--------------------------------------------------
{'c8kv1': Host: c8kv1}
--------------------------------------------------查找组内的设备--------------------------------------------------
{Host: c8kv2, Host: c8kv1}
<class 'set'>
<class 'nornir.core.inventory.Host'>
c8kv2
<class 'nornir.core.inventory.Host'>
c8kv1
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# 
```

## 2.2 nornir任务（nornir_2_tasks.py）

1、nornir任务
nornir_2_tasks.py
```python
# https://nornir.readthedocs.io/en/latest/tutorial/tasks.html
from nornir import InitNornir
# pip3 install nornir-utils
from nornir_utils.plugins.functions import print_result
from nornir.core.task import Task, Result
# Nornir加载配置文件
nr = InitNornir(config_file="config.yaml")
# 通过过滤提取,希望应用Task(任务)的主机
nr = nr.filter(
    type="router",
    # site='beijing'
)


print('-'*50 + 'hello_world' + '-'*50)


# hello world
# Task, Result都是在控制类型而已, Python函数一般不控制输入和输出类型,但是可以通过下面的方式来控制类型
# 传入的参数task类型为Task
# 输出的结果类型为Result
def hello_world(task: Task) -> Result:
    result_str = f"name:{task.host.name} site:{task.host['site']} says hello world!"
    # ~~~~ 此处可以添加各种基于host的操作 ~~~
    return Result(  # Result必须包含如下两个部分:
        host=task.host,     # 1.执行的主机
        result=result_str   # 2.执行的结果
    )


result = nr.run(
    # name='task hello world',  # 不定义name, 名字将会使用函数的名字 hello_world
    task=hello_world
)

# print_result漂亮的打印整个执行过程,打印显示而已!
print_result(result)

# 提取结果 .result与[0] 效果等价
# result['c8kv1'].result为此次任务执行的结果, result=f"{task.host.name} says hello world!"
print(f"本次任务C8Kv1的结果为: {result['c8kv1'].result}")
print(f"本次任务C8Kv2的结果为: {result['c8kv2'][0]}")

for device, task_result in result.items():
    print(f"本次任务{device.upper()}的结果为:\n"  # device就是一个字符串
          # --------------------------------------------------------
          #     return Result(  # Result必须包含如下两个部分:
          #         host=task.host,     # 1.执行的主机
          #         result=result_str   # 2.执行的结果
          #     )
          # --------------------------------------------------------
          f"\t Host:{task_result.host} \n"
          f"\t Steps:{len(task_result)} \n"
          f"\t Final Result:{task_result[0]} \n"
          f"\t Final Result:{task_result.result}")

print('-'*50 + '传参数' + '-'*50)


# 添加参数
# Task, str, Result都是在控制类型而已, 传入的参数为text, 类型为str
def say(task: Task, text: str) -> Result:
    # 可以把任务中每一个host的属性提取出来
    # task.host.name
    # task.host.hostname
    # 提取host的数据(data)下的键'site'所对应的值
    # task.host['site']
    result_str = f"{task.host.name} ({task.host.hostname}) says {text} at site {task.host['site']}"  # 做了一个简单的字符串拼接
    # ~~~~ 此处可以添加各种基于host的操作 ~~~
    return Result(
        host=task.host,     # 1.执行的主机
        result=result_str   # 2.执行的结果
    )


result = nr.run(
    name="more parameters",  # 配置了任务名称
    task=say,
    text="welcome to qytang!"  # 传递参数text
)
# print_result漂亮的打印整个执行过程,打印显示而已!
print_result(result)

# 提取结果 .result与[0] 效果等价
# result['c8kv1'].result为此次任务执行的结果, result=f"{task.host.name} says {text}"
print(f"本次任务C8Kv1的结果为: {result['c8kv1'].result}")
print(f"本次任务C8Kv2的结果为: {result['c8kv2'][0]}")


for device, task_result in result.items():
    print(f"本次任务{device.upper()}的结果为:\n"  # device就是一个字符串
          # --------------------------------------------------------
          #     return Result(
          #         host=task.host,     # 1.执行的主机
          #         result=result_str   # 2.执行的结果
          #     )
          # --------------------------------------------------------
          f"\t Host:{task_result.host} \n"
          f"\t Steps:{len(task_result)} \n"
          f"\t Final Result:{task_result[0]} \n"
          f"\t Final Result:{task_result.result}")

print('-'*50 + '一组任务' + '-'*50)


# 传入一个数, 返回一个列表字符串的函数
def count(task: Task, number: int) -> Result:
    return Result(
        host=task.host,
        result=[f'{task.host.name}:{n}' for n in range(0, number)]
    )


# 任务组
def greet_and_count(task: Task, number: int) -> Result:
    # 第一个任务say
    task1_result = task.run(
                            name="Greeting is the polite thing to do",  # 任务一
                            task=say,
                            text="hi!",
                        )

    # 第二个任务count
    task2_result = task.run(
                            name="Counting beans",  # 任务二
                            task=count,
                            number=number + int(len(task1_result.result)/10),  # 第二步可以提取第一步的运行结果
                        )

    # 第三个任务say
    task3_result = task.run(
                            name="We should say bye too",  # 任务三
                            task=say,
                            text=len(task2_result.result) * "bye!",  # 第三步可以提取第二步的运行结果
                        )

    # 可以采集之前任务执行的结果， 然后进行操作
    # ~~~ 此处可以添加更多逻辑操作 ~~~

    final_number = len(task1_result.result) + len(task2_result.result) + len(task3_result.result) + number

    # 判断最终的数final_number是奇数还是偶数
    even_or_odds = "odd" if final_number % 2 == 1 else "even"  # 条件语句
    return Result(
        host=task.host,  # 应用到主机
        result=f"{task.host} counted {even_or_odds} times!",  # 返回最终结果
    )


result = nr.run(
    name="Counting to 5 while being very polite",
    task=greet_and_count,  # 运行任务组
    number=5,  # 传入数
)

print_result(result)
# 采集C8Kv1执行的最终结果
print(f"本次任务C8Kv1的结果为: {result['c8kv1'].result}")  # result=f"{task.host} counted {even_or_odds} times!"

# 采集C8Kv2执行的最终结果
print(f"本次任务C8Kv2的结果为: {result['c8kv2'][0]}")  # result=f"{task.host} counted {even_or_odds} times!"

# -----------获取分步骤结果-----------
# 第一步结果 [第0步是最终结果]
print(f"Step1 result: {result['c8kv2'][1]}")
# 第二步结果
print(f"Step2 result: {result['c8kv2'][2]}")
# 第三步结果
print(f"Step3 result: {result['c8kv2'][3]}")

# --------------------------一次性打印所有结果--------------------------------
for device in result:
    print('-'*30 + device + '-'*30)
    print(f"本次任务{device.upper()}的最终结果为: {result[device].result}")
    for i in range(1, len(result[device])):
        print(f"本次任务{device.upper()}的{i}号任务的结果为: {result[device][i]}")
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_2_tasks.py
--------------------------------------------------hello_world--------------------------------------------------
hello_world*********************************************************************
* c8kv1 ** changed : False *****************************************************
vvvv hello_world ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
name:c8kv1 site:beijing says hello world!
^^^^ END hello_world ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : False *****************************************************
vvvv hello_world ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
name:c8kv2 site:shanghai says hello world!
^^^^ END hello_world ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
本次任务C8Kv1的结果为: name:c8kv1 site:beijing says hello world!
本次任务C8Kv2的结果为: name:c8kv2 site:shanghai says hello world!
本次任务C8KV1的结果为:
         Host:c8kv1 
         Steps:1 
         Final Result:name:c8kv1 site:beijing says hello world! 
         Final Result:name:c8kv1 site:beijing says hello world!
本次任务C8KV2的结果为:
         Host:c8kv2 
         Steps:1 
         Final Result:name:c8kv2 site:shanghai says hello world! 
         Final Result:name:c8kv2 site:shanghai says hello world!
--------------------------------------------------传参数--------------------------------------------------
more parameters*****************************************************************
* c8kv1 ** changed : False *****************************************************
vvvv more parameters ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
c8kv1 (192.168.31.11) says welcome to qytang! at site beijing
^^^^ END more parameters ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : False *****************************************************
vvvv more parameters ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
c8kv2 (192.168.31.12) says welcome to qytang! at site shanghai
^^^^ END more parameters ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
本次任务C8Kv1的结果为: c8kv1 (192.168.31.11) says welcome to qytang! at site beijing
本次任务C8Kv2的结果为: c8kv2 (192.168.31.12) says welcome to qytang! at site shanghai
本次任务C8KV1的结果为:
         Host:c8kv1 
         Steps:1 
         Final Result:c8kv1 (192.168.31.11) says welcome to qytang! at site beijing 
         Final Result:c8kv1 (192.168.31.11) says welcome to qytang! at site beijing
本次任务C8KV2的结果为:
         Host:c8kv2 
         Steps:1 
         Final Result:c8kv2 (192.168.31.12) says welcome to qytang! at site shanghai 
         Final Result:c8kv2 (192.168.31.12) says welcome to qytang! at site shanghai
--------------------------------------------------一组任务--------------------------------------------------
Counting to 5 while being very polite*******************************************
* c8kv1 ** changed : False *****************************************************
vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv INFO
c8kv1 counted odd times!
---- Greeting is the polite thing to do ** changed : False --------------------- INFO
c8kv1 (192.168.31.11) says hi! at site beijing
---- Counting beans ** changed : False ----------------------------------------- INFO
[ 'c8kv1:0',
  'c8kv1:1',
  'c8kv1:2',
  'c8kv1:3',
  'c8kv1:4',
  'c8kv1:5',
  'c8kv1:6',
  'c8kv1:7',
  'c8kv1:8']
---- We should say bye too ** changed : False ---------------------------------- INFO
c8kv1 (192.168.31.11) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site beijing
^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : False *****************************************************
vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv INFO
c8kv2 counted odd times!
---- Greeting is the polite thing to do ** changed : False --------------------- INFO
c8kv2 (192.168.31.12) says hi! at site shanghai
---- Counting beans ** changed : False ----------------------------------------- INFO
[ 'c8kv2:0',
  'c8kv2:1',
  'c8kv2:2',
  'c8kv2:3',
  'c8kv2:4',
  'c8kv2:5',
  'c8kv2:6',
  'c8kv2:7',
  'c8kv2:8']
---- We should say bye too ** changed : False ---------------------------------- INFO
c8kv2 (192.168.31.12) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site shanghai
^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
本次任务C8Kv1的结果为: c8kv1 counted odd times!
本次任务C8Kv2的结果为: c8kv2 counted odd times!
Step1 result: c8kv2 (192.168.31.12) says hi! at site shanghai
Step2 result: ['c8kv2:0', 'c8kv2:1', 'c8kv2:2', 'c8kv2:3', 'c8kv2:4', 'c8kv2:5', 'c8kv2:6', 'c8kv2:7', 'c8kv2:8']
Step3 result: c8kv2 (192.168.31.12) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site shanghai
------------------------------c8kv1------------------------------
本次任务C8KV1的最终结果为: c8kv1 counted odd times!
本次任务C8KV1的1号任务的结果为: c8kv1 (192.168.31.11) says hi! at site beijing
本次任务C8KV1的2号任务的结果为: ['c8kv1:0', 'c8kv1:1', 'c8kv1:2', 'c8kv1:3', 'c8kv1:4', 'c8kv1:5', 'c8kv1:6', 'c8kv1:7', 'c8kv1:8']
本次任务C8KV1的3号任务的结果为: c8kv1 (192.168.31.11) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site beijing
------------------------------c8kv2------------------------------
本次任务C8KV2的最终结果为: c8kv2 counted odd times!
本次任务C8KV2的1号任务的结果为: c8kv2 (192.168.31.12) says hi! at site shanghai
本次任务C8KV2的2号任务的结果为: ['c8kv2:0', 'c8kv2:1', 'c8kv2:2', 'c8kv2:3', 'c8kv2:4', 'c8kv2:5', 'c8kv2:6', 'c8kv2:7', 'c8kv2:8']
本次任务C8KV2的3号任务的结果为: c8kv2 (192.168.31.12) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site shanghai
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# 
```

## 2.3 nornir处理结果（nornir_3_processing_results.py）

1、nornir处理结果
nornir_3_processing_results.py
```python
# https://nornir.readthedocs.io/en/latest/tutorial/task_results.html
import logging
from nornir import InitNornir
from nornir.core.task import Task, Result
from nornir_utils.plugins.functions import print_result

# Nornir加载配置文件
nr = InitNornir(config_file="config.yaml")

# 通过过滤提取,希望应用Task(任务)的设备, 类型为router的设备
cmh = nr.filter(type="router")


# 传入一个数, 返回一个列表字符串的函数
def count(task: Task, number: int) -> Result:
    return Result(
        host=task.host,
        result=[f'{task.host.name}:{n}' for n in range(0, number)]
    )


# 修改原始的say函数, 在特定条件下抛出异常
def say(task: Task, text: str) -> Result:
    # 条件语句实战， 如果是C8Kv1强行抛出异常
    if task.host.name == "c8kv1":
        raise Exception("I can't say anything right now")
        # -------------------------------------强行抛出告警--------------------------------------
        # vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv ERROR
        # Subtask: Greeting is the polite thing to do (failed)
        #
        # ---- Greeting is the polite thing to do ** changed : False --------------------- ERROR
        # Traceback (most recent call last):
        #   File "/root/.virtualenvs/opensourcesoftware/lib/python3.11/site-packages/nornir/core/task.py", line 98,
        #   in start
        #     r = self.task(self, **self.params)
        #         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        #   File "/opensourcesoftware/open_source_software_1_2_Nornir/nornir_3_processing_results.py", line 26, in say
        #     raise Exception("I can't say anything right now")
        # Exception: I can't say anything right now

    # 可以把任务中每一个host的属性提取出来
    # task.host.name
    # task.host.hostname
    # 提取host的数据(data)下的键'site'所对应的值
    # task.host['site']
    result_str = f"{task.host.name} ({task.host.hostname}) says {text} at site {task.host['site']}"  # 做了一个简单的字符串拼接
    # ~~~~ 此处可以添加各种基于host的操作 ~~~
    return Result(
        host=task.host,     # 1.执行的主机
        result=result_str   # 2.执行的结果
    )


# 任务组
def greet_and_count(task: Task, number: int):
    # 第一个任务say
    task1_result = task.run(
                            name="Greeting is the polite thing to do",  # 任务一
                            severity_level=logging.DEBUG,  # 设置任务的日志级别, 默认级别为INFO
                            task=say,
                            text="hi!",
                        )

    # 第二个任务count
    task2_result = task.run(
                            name="Counting beans",  # 任务二
                            task=count,
                            number=number + int(len(task1_result.result)/10),  # 第二步可以提起第一步的运行结果
                        )

    # 第三个任务say
    task3_result = task.run(
                            name="We should say bye too",  # 任务三
                            severity_level=logging.DEBUG,  # 设置任务的日志级别, 默认级别为INFO
                            task=say,
                            text=len(task2_result.result) * "bye!"  # 第三步可以提起第二步的运行结果
                        )

    # 可以采集之前任务执行的结果， 然后进行操作
    # ~~~ 此处可以添加更多逻辑操作 ~~~
    final_number = len(task1_result.result) + len(task2_result.result) + len(task3_result.result) + number

    # 判断最终的数final_number是奇数还是偶数
    even_or_odds = "odd" if final_number % 2 == 1 else "even"  # 条件语句
    return Result(
        host=task.host,  # 应用到主机
        result=f"{task.host} counted {even_or_odds} times!",  # 返回最终结果
        changed=True if even_or_odds == "odd" else False,     # 判断最终的数final_number是奇数还是偶数
    )


result = cmh.run(
    name="Counting to 5 while being very polite",
    task=greet_and_count,  # 运行任务组
    number=5,  # 传入数
)

# 默认print_result打印级别为INFO以上事件, 设置成为logging.DEBUG的任务将不会被打印显示
print('-'*50 + 'print_result执行结果' + '-'*50)
print_result(result)
print('-'*50 + 'print_result执行结果' + '-'*50)

# -------------------------------------------------C8Kv1执行结果（抛出异常就结束了）-------------------------------------------------
# Counting to 5 while being very polite*******************************************
# * c8kv1 ** changed : False *****************************************************
# vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv ERROR
# Subtask: Greeting is the polite thing to do (failed)
#
# ---- Greeting is the polite thing to do ** changed : False --------------------- ERROR
# Traceback (most recent call last):
#   File "/root/.virtualenvs/opensourcesoftware/lib/python3.11/site-packages/nornir/core/task.py", line 98, in start
#     r = self.task(self, **self.params)
#         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#   File "/opensourcesoftware/open_source_software_1_2_Nornir/nornir_3_processing_results.py", line 26, in say
#     raise Exception("I can't say anything right now")
# Exception: I can't say anything right now

# -------------------------------------------------C8Kv2执行结果（只打印了最终结果，和第二步任务！）-------------------------------------------------
# * c8kv2 ** changed : False *****************************************************
# vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv INFO
# c8kv2 counted odd times!
# ---- Counting beans ** changed : False ----------------------------------------- INFO
# [ 'c8kv2:0',
#   'c8kv2:1',
#   'c8kv2:2',
#   'c8kv2:3',
#   'c8kv2:4',
#   'c8kv2:5',
#   'c8kv2:6',
#   'c8kv2:7',
#   'c8kv2:8']
# ^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

# ========================官方对打印严重级别的介绍========================
# As you probably noticed, not all the tasks were printed.
# This is due to the severity_level argument we passed.
# This let’s us flag tasks with any of the logging levels.
# Then print_result is able to follow logging rules to print the results.
# By default only tasks marked as INFO will be printed
# (this is also the default for the tasks if none is specified).

# 可以修改print_result打印的级别为logging.DEBUG, 这样就可以打印所有的事件!
print('-'*50 + 'print_result 打印的级别为logging.DEBUG 执行结果' + '-'*50)
print_result(result, severity_level=logging.DEBUG)
print('-'*50 + 'print_result 打印的级别为logging.DEBUG 执行结果' + '-'*50)

# 选择打印某一个步骤
print('-'*50 + 'print_result 打印某一个步骤 执行结果' + '-'*50)
print_result(result['c8kv2'][2])
print('-'*50 + 'print_result 打印某一个步骤 执行结果' + '-'*50)
# 你可以提取什么设备'c8kv1',第几次任务的结果
# .result 为 最终返回结果              :c8kv1 counted odd times!
# [0] 为 最终返回结果                  :c8kv1 counted odd times!
# [1] 为 第一个task say的返回结果       :c8kv1 says hi!
# [2] 为 task count的返回结果          :[0, 1, 2, 3, 4]
# [3] 为 第二个task say的返回结果       :c8kv1 says bye!
print(result['c8kv2'].result)
print(result['c8kv2'][0])
print(result['c8kv2'][1])
print(result['c8kv2'][2])
print(result['c8kv2'][3])

# 查看任何一个设备的任务是否failed
print('-'*50 + '查看任何一个设备的任务是否failed' + '-'*50)
print("if failed: ", result["c8kv1"].failed)

# 最终任务changed的结果
# -----------------------
# 在Nornir中，changed表示任务执行是否导致了目标系统的状态变更。默认情况下，
# 所有任务的changed标志都是False。要标记一个任务为changed，
# 需要在创建Result对象时显式设置这个参数。
# -----------------------
print('-'*50 + '最终任务changed的结果' + '-'*50)
print("changed: ", result["c8kv2"].changed)

# 每一个小步骤changed的结果
print('-'*50 + '每一个小步骤changed的结果' + '-'*50)
print("changed: ", result["c8kv2"][1].changed)
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_3_processing_results.py
--------------------------------------------------print_result执行结果--------------------------------------------------
Counting to 5 while being very polite*******************************************
* c8kv1 ** changed : False *****************************************************
vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv ERROR
Subtask: Greeting is the polite thing to do (failed)

---- Greeting is the polite thing to do ** changed : False --------------------- ERROR
Traceback (most recent call last):
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/nornir/core/task.py", line 98, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_3_processing_results.py", line 26, in say
    raise Exception("I can't say anything right now")
Exception: I can't say anything right now

^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : True ******************************************************
vvvv Counting to 5 while being very polite ** changed : True vvvvvvvvvvvvvvvvvvv INFO
c8kv2 counted odd times!
---- Counting beans ** changed : False ----------------------------------------- INFO
[ 'c8kv2:0',
  'c8kv2:1',
  'c8kv2:2',
  'c8kv2:3',
  'c8kv2:4',
  'c8kv2:5',
  'c8kv2:6',
  'c8kv2:7',
  'c8kv2:8']
^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
--------------------------------------------------print_result执行结果--------------------------------------------------
--------------------------------------------------print_result 打印的级别为logging.DEBUG 执行结果--------------------------------------------------
Counting to 5 while being very polite*******************************************
* c8kv1 ** changed : False *****************************************************
vvvv Counting to 5 while being very polite ** changed : False vvvvvvvvvvvvvvvvvv ERROR
Subtask: Greeting is the polite thing to do (failed)

---- Greeting is the polite thing to do ** changed : False --------------------- ERROR
Traceback (most recent call last):
  File "/root/study/NetDevOps/opensourcesoftware-2026/.venv/lib64/python3.11/site-packages/nornir/core/task.py", line 98, in start
    r = self.task(self, **self.params)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_3_processing_results.py", line 26, in say
    raise Exception("I can't say anything right now")
Exception: I can't say anything right now

^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : True ******************************************************
vvvv Counting to 5 while being very polite ** changed : True vvvvvvvvvvvvvvvvvvv INFO
c8kv2 counted odd times!
---- Greeting is the polite thing to do ** changed : False --------------------- DEBUG
c8kv2 (192.168.31.12) says hi! at site shanghai
---- Counting beans ** changed : False ----------------------------------------- INFO
[ 'c8kv2:0',
  'c8kv2:1',
  'c8kv2:2',
  'c8kv2:3',
  'c8kv2:4',
  'c8kv2:5',
  'c8kv2:6',
  'c8kv2:7',
  'c8kv2:8']
---- We should say bye too ** changed : False ---------------------------------- DEBUG
c8kv2 (192.168.31.12) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site shanghai
^^^^ END Counting to 5 while being very polite ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
--------------------------------------------------print_result 打印的级别为logging.DEBUG 执行结果--------------------------------------------------
--------------------------------------------------print_result 打印某一个步骤 执行结果--------------------------------------------------
---- c8kv2: Counting beans ** changed : False ---------------------------------- INFO
[ 'c8kv2:0',
  'c8kv2:1',
  'c8kv2:2',
  'c8kv2:3',
  'c8kv2:4',
  'c8kv2:5',
  'c8kv2:6',
  'c8kv2:7',
  'c8kv2:8']
--------------------------------------------------print_result 打印某一个步骤 执行结果--------------------------------------------------
c8kv2 counted odd times!
c8kv2 counted odd times!
c8kv2 (192.168.31.12) says hi! at site shanghai
['c8kv2:0', 'c8kv2:1', 'c8kv2:2', 'c8kv2:3', 'c8kv2:4', 'c8kv2:5', 'c8kv2:6', 'c8kv2:7', 'c8kv2:8']
c8kv2 (192.168.31.12) says bye!bye!bye!bye!bye!bye!bye!bye!bye! at site shanghai
--------------------------------------------------查看任何一个设备的任务是否failed--------------------------------------------------
if failed:  True
--------------------------------------------------最终任务changed的结果--------------------------------------------------
changed:  True
--------------------------------------------------每一个小步骤changed的结果--------------------------------------------------
changed:  False
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# 
```

## 2.4 nornir最终任务（nornir_final_task.py）

1、注意
运行该脚本，要保证Vault是解锁状态，否则无法执行。

2、nornir最终任务
nornir_final_task.py
```python
from nornir import InitNornir
from nornir.core.task import Task, Result
from netmiko import Netmiko
# pip3 install nornir-netmiko
from nornir_netmiko.tasks import netmiko_send_command  # Netmiko发送exec命令(show命令)
from nornir_netmiko.tasks import netmiko_send_config  # Netmiko发送配置命令

# pip3 install nornir-jinja2
from nornir_jinja2.plugins.tasks import template_file   # Jinja2读取模板的Task

# pip3 install nornir-utils
from nornir_utils.plugins.functions import print_result
from vault.python_script.vault_1_init import client


# 加载配置文件config.yaml
nr = InitNornir(
    config_file="config.yaml",
    # dry_run=True
)

# 过滤出路由器
routers = nr.filter(
    type="router",
    # site='beijing'
)

# 过滤出防火墙
asas = nr.filter(
    type="firewall",
    # site='beijing'
)

# 模板目录
templates_path = './templates/'

# 从vault读取信息,并更新nornir inventory(写入认证用的用户名和密码)
for host in routers.inventory.hosts.keys():
    # routers.inventory.hosts 是如下字典
    # {'c8kv1': Host: c8kv1, 'c8kv2': Host: c8kv2}

    # routers.inventory.hosts.keys()
    # ['c8kv1', 'c8kv2']

    # 从vault读取用户名和密码
    vault_data = client.secrets.kv.v2.read_secret_version(
                    mount_point='qytang',
                    path=f'{nr.inventory.hosts[host].platform}/cred',
                    raise_on_deleted_version=True
                    )
    cred_data = vault_data['data']['data']
    # 更新nornir inventory对应host的用户名和密码
    # c8kv1:
    #     groups:
    #         - cisco_ios
    #     hostname: 10.10.1.1
    #     username: admin
    #     password: Cisc0123

    # 写入设备(<class 'nornir.core.inventory.Host'>)的username属性
    nr.inventory.hosts[host].username = cred_data.get('username')
    # 写入设备(<class 'nornir.core.inventory.Host'>)的password属性
    nr.inventory.hosts[host].password = cred_data.get('password')

for host in asas.inventory.hosts.keys():
    # 从vault读取用户名,密码和secret密码
    vault_data = client.secrets.kv.v2.read_secret_version(
                    mount_point='qytang',
                    path=f'{nr.inventory.hosts[host].platform}/cred',
                    raise_on_deleted_version=True
                    )
    cred_data = vault_data['data']['data']
    # 更新nornir inventory对应host的用户名,密码和secret密码
    # asa1:
    #     groups:
    #         - cisco_asa
    #     hostname: 192.168.1.3
    #     username: admin
    #     password: Cisc0123
    #     connection_options:
    #         netmiko:
    #             extras:
    #                 secret: Cisc0123
    nr.inventory.hosts[host].username = cred_data.get('username')
    nr.inventory.hosts[host].password = cred_data.get('password')
    nr.inventory.hosts[host].connection_options['netmiko'].extras['secret'] = cred_data.get('secret')


def qyt_netmiko_send_command(task: Task, command_string: str) -> Result:
    device_info = {
                    'host': task.host.hostname,
                    'username': task.host.username,
                    'password': task.host.password,
                    'device_type': task.host.platform
    }
    try:
        net_connect = Netmiko(**device_info)
        return Result(
            host=task.host,
            result=net_connect.send_command(command_string, use_textfsm=True)
        )

    except Exception as e:
        print(f'connection error ip: {task.host.hostname} error: {str(e)}')


# 执行show命令
# 路由器show ip inter brief
netmiko_show_result = routers.run(
                                  # task=netmiko_send_command,
                                  task=qyt_netmiko_send_command,
                                  name='Nornir执行Show命令',
                                  command_string="show ip inter brie")
print_result(netmiko_show_result)


# 打印返回结果
for device_name in netmiko_show_result:
    print('-'*50 + 'start' + '-'*50)
    print(device_name)        # c8kv1
    print(type(device_name))  # <class 'str'>
    print('='*50 + device_name + '='*50)
    print(type(netmiko_show_result[device_name].result))  # <class 'str'>
    print(netmiko_show_result[device_name].result)        # show命令的完整结果
    print('-' * 50 + 'end' + '-' * 50)


# 配置路由器函数
def config_routers(task):
    # -------------------------------配置接口-------------------------
    # 读取模板,并且通过参数render为具体配置
    ios_interface_template = task.run(
        name='第一步.1:读取IOS接口配置模板',
        task=template_file,  # Jinja2读取模板的Task
        template='cisco_ios_interface.template',  # 模板名
        path=templates_path  # 模板目录
    )
    # print(ios_interface_template.result)  # 多行字符串
    # print(ios_interface_template.result.split('\n'))  # 列表， 包含每一行的命令
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表, 默认结果为多行字符串
    task.run(task=netmiko_send_config,
             name='第一步.2:配置路由器接口',
             config_commands=ios_interface_template.result.split('\n'),  # 注意此处提取了上一步操作的结果
             cmd_verify=True)

    # -------------------------------配置OSPF-------------------------
    # 读取模板,并且通过参数render为具体配置
    ospf_template = task.run(
        task=template_file,  # Jinja2读取模板的Task
        name='第二步.1:读取路由器OSPF模板',
        template='cisco_ios_ospf.template',  # 模板名
        path=templates_path  # 模板目录
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表, 默认结果为多行字符串
    task.run(task=netmiko_send_config,
             name='第二步.2:配置路由器OSPF',
             config_commands=ospf_template.result.split('\n'),  # 注意此处提取了上一步操作的结果
             cmd_verify=True)

    # -------------------------------配置SNMP-------------------------
    # 读取模板,并且通过参数render为具体配置
    snmp_template = task.run(
        task=template_file,  # Jinja2读取模板的Task
        name='第三步.1:读取路由器SNMP模板',
        template='cisco_ios_snmp.template',  # 模板名
        path=templates_path  # 模板目录
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表, 默认结果为多行字符串
    task.run(task=netmiko_send_config,
             name='第三步.2:配置路由器SNMP',
             config_commands=snmp_template.result.split('\n'),  # 注意此处提取了上一步操作的结果
             cmd_verify=True)

    # -------------------------------配置Logging-------------------------
    # 读取模板,并且通过参数render为具体配置
    logging_template = task.run(
        task=template_file,  # Jinja2读取模板的Task
        name='第四步.1:读取路由器Logging模板',
        template='cisco_ios_logging.template',  # 模板名
        path=templates_path  # 模板目录
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表, 默认结果为多行字符串
    task.run(task=netmiko_send_config,
             name='第四步.2:配置路由器Logging',
             config_commands=logging_template.result.split('\n'),  # 注意此处提取了上一步操作的结果
             cmd_verify=True)


# 执行配置路由器并打印结果
run_result = routers.run(task=config_routers,
                         name='配置路由器',)
print_result(run_result)


# 配置防火墙函数
def config_asas(task):
    # -------------------------------配置接口-------------------------
    asa_interface_template = task.run(
        task=template_file,
        name='第一步.1: 读取ASA接口配置模板',
        template='asa_interface.template',
        path=templates_path
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表
    task.run(task=netmiko_send_config,
             name='第一步.2: 配置ASA接口',
             config_commands=asa_interface_template.result.split('\n'),
             cmd_verify=True)

    # -------------------------------配置路由-------------------------
    asa_route_template = task.run(
        task=template_file,
        name='第二步.1: 读取ASA路由配置模板',
        template='asa_route.template',
        path=templates_path
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表
    task.run(task=netmiko_send_config,
             name='第二步.2: 配置ASA路由',
             config_commands=asa_route_template.result.split('\n'),
             cmd_verify=True)

    # -------------------配置Object, Static PAT and ACL---------------
    asa_object_and_static_pat_and_acl_template = task.run(
        task=template_file,
        name='第三步.1: 读取Object, Static PAT和ACL的配置模板',
        template='asa_object_and_static_pat_and_acl.template',
        path=templates_path
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表
    task.run(task=netmiko_send_config,
             name='第三步.2: 配置ASA Object, Static PAT和ACL',
             config_commands=asa_object_and_static_pat_and_acl_template.result.split('\n'),
             cmd_verify=True)

    # ---------------------------------配置SNMP-----------------------
    asa_snmp_template = task.run(
        task=template_file,
        name='第四步.1: 读取ASA SNMP配置模板',
        template='asa_snmp.template',
        path=templates_path
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表
    task.run(task=netmiko_send_config,
             name='第四步.2: 配置ASA SNMP',
             config_commands=asa_snmp_template.result.split('\n'),
             cmd_verify=True)

    # ---------------------------------配置Logging-----------------------
    asa_logging_template = task.run(
        task=template_file,
        name='第五步.1: 读取ASA Logging配置模板',
        template='asa_logging.template',
        path=templates_path
    )
    # 传入具体配置, 对设备进行配置, 注意需要".split('\n')"把配置转换为列表
    task.run(task=netmiko_send_config,
             name='第五步.2: 配置ASA Logging',
             config_commands=asa_logging_template.result.split('\n'),
             cmd_verify=True)


# 执行配置防火墙并打印结果
run_result = asas.run(task=config_asas,
                      name='配置ASA防火墙',
                      )
print_result(run_result)
```
```
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# /root/study/NetDevOps/opensourcesoftware-2026/.venv/bin/python /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_1_2_Nornir/nornir_final_task.py
True
False
Nornir执行Show命令******************************************************************
* c8kv1 ** changed : False *****************************************************
vvvv Nornir执行Show命令 ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
[ { 'interface': 'GigabitEthernet1',
    'ip_address': '192.168.31.11',
    'proto': 'up',
    'status': 'up'},
  { 'interface': 'GigabitEthernet2',
    'ip_address': '137.78.5.254',
    'proto': 'up',
    'status': 'up'},
  { 'interface': 'GigabitEthernet3',
    'ip_address': '61.128.1.254',
    'proto': 'up',
    'status': 'up'}]
^^^^ END Nornir执行Show命令 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : False *****************************************************
vvvv Nornir执行Show命令 ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
[ { 'interface': 'GigabitEthernet1',
    'ip_address': '192.168.31.12',
    'proto': 'up',
    'status': 'up'},
  { 'interface': 'GigabitEthernet2',
    'ip_address': '61.128.1.1',
    'proto': 'up',
    'status': 'up'},
  { 'interface': 'GigabitEthernet3',
    'ip_address': '202.100.1.1',
    'proto': 'up',
    'status': 'up'}]
^^^^ END Nornir执行Show命令 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
--------------------------------------------------start--------------------------------------------------
c8kv1
<class 'str'>
==================================================c8kv1==================================================
<class 'list'>
[{'interface': 'GigabitEthernet1', 'ip_address': '192.168.31.11', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet2', 'ip_address': '137.78.5.254', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet3', 'ip_address': '61.128.1.254', 'status': 'up', 'proto': 'up'}]
--------------------------------------------------end--------------------------------------------------
--------------------------------------------------start--------------------------------------------------
c8kv2
<class 'str'>
==================================================c8kv2==================================================
<class 'list'>
[{'interface': 'GigabitEthernet1', 'ip_address': '192.168.31.12', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet2', 'ip_address': '61.128.1.1', 'status': 'up', 'proto': 'up'}, {'interface': 'GigabitEthernet3', 'ip_address': '202.100.1.1', 'status': 'up', 'proto': 'up'}]
--------------------------------------------------end--------------------------------------------------
配置路由器***************************************************************************
* c8kv1 ** changed : True ******************************************************
vvvv 配置路由器 ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- 第一步.1:读取IOS接口配置模板 ** changed : False -------------------------------------- INFO
    interface Loopback0
          ip address 1.1.1.1 255.255.255.255
          no shutdown
    interface GigabitEthernet2
          ip address 137.78.5.254 255.255.255.0
          no shutdown
    interface GigabitEthernet3
          ip address 61.128.1.254 255.255.255.0
          no shutdown

---- 第一步.2:配置路由器接口 ** changed : True ------------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv1(config)#    interface Loopback0
C8Kv1(config-if)#          ip address 1.1.1.1 255.255.255.255
C8Kv1(config-if)#          no shutdown
C8Kv1(config-if)#    interface GigabitEthernet2
C8Kv1(config-if)#          ip address 137.78.5.254 255.255.255.0
C8Kv1(config-if)#          no shutdown
C8Kv1(config-if)#    interface GigabitEthernet3
C8Kv1(config-if)#          ip address 61.128.1.254 255.255.255.0
C8Kv1(config-if)#          no shutdown
C8Kv1(config-if)#
C8Kv1(config-if)#end
C8Kv1#
---- 第二步.1:读取路由器OSPF模板 ** changed : False -------------------------------------- INFO
router ospf 1
    router-id 1.1.1.1
          network 137.78.5.0 0.0.0.255 area 0
          network 61.128.1.0 0.0.0.255 area 0
    
---- 第二步.2:配置路由器OSPF ** changed : True ----------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv1(config)#router ospf 1
C8Kv1(config-router)#    router-id 1.1.1.1
C8Kv1(config-router)#          network 137.78.5.0 0.0.0.255 area 0
C8Kv1(config-router)#          network 61.128.1.0 0.0.0.255 area 0
C8Kv1(config-router)#
C8Kv1(config-router)#end
C8Kv1#
---- 第三步.1:读取路由器SNMP模板 ** changed : False -------------------------------------- INFO
snmp-server location BJQYT
snmp-server contact cq_bomb
snmp-server community qytangro RO
snmp-server community qytangrw RW
---- 第三步.2:配置路由器SNMP ** changed : True ----------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv1(config)#snmp-server location BJQYT
C8Kv1(config)#snmp-server contact cq_bomb
C8Kv1(config)#snmp-server community qytangro RO
C8Kv1(config)#snmp-server community qytangrw RW
C8Kv1(config)#end
C8Kv1#
---- 第四步.1:读取路由器Logging模板 ** changed : False ----------------------------------- INFO
logging trap debugging
    logging host 10.10.1.205

---- 第四步.2:配置路由器Logging ** changed : True -------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv1(config)#logging trap debugging
C8Kv1(config)#    logging host 10.10.1.205
C8Kv1(config)#
C8Kv1(config)#end
C8Kv1#
^^^^ END 配置路由器 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* c8kv2 ** changed : True ******************************************************
vvvv 配置路由器 ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- 第一步.1:读取IOS接口配置模板 ** changed : False -------------------------------------- INFO
    interface Loopback0
          ip address 2.2.2.2 255.255.255.255
          no shutdown
    interface GigabitEthernet2
          ip address 61.128.1.1 255.255.255.0
          no shutdown
    interface GigabitEthernet3
          ip address 202.100.1.1 255.255.255.0
          no shutdown

---- 第一步.2:配置路由器接口 ** changed : True ------------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv2(config)#    interface Loopback0
C8Kv2(config-if)#          ip address 2.2.2.2 255.255.255.255
C8Kv2(config-if)#          no shutdown
C8Kv2(config-if)#    interface GigabitEthernet2
C8Kv2(config-if)#          ip address 61.128.1.1 255.255.255.0
C8Kv2(config-if)#          no shutdown
C8Kv2(config-if)#    interface GigabitEthernet3
C8Kv2(config-if)#          ip address 202.100.1.1 255.255.255.0
C8Kv2(config-if)#          no shutdown
C8Kv2(config-if)#
C8Kv2(config-if)#end
C8Kv2#
---- 第二步.1:读取路由器OSPF模板 ** changed : False -------------------------------------- INFO
router ospf 1
    router-id 2.2.2.2
          network 61.128.1.0 0.0.0.255 area 0
          network 202.100.1.0 0.0.0.255 area 0
    
---- 第二步.2:配置路由器OSPF ** changed : True ----------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv2(config)#router ospf 1
C8Kv2(config-router)#    router-id 2.2.2.2
C8Kv2(config-router)#          network 61.128.1.0 0.0.0.255 area 0
C8Kv2(config-router)#          network 202.100.1.0 0.0.0.255 area 0
C8Kv2(config-router)#
C8Kv2(config-router)#end
C8Kv2#
---- 第三步.1:读取路由器SNMP模板 ** changed : False -------------------------------------- INFO
snmp-server location BJQYT
snmp-server contact cq_bomb
snmp-server community qytangro RO
snmp-server community qytangrw RW
---- 第三步.2:配置路由器SNMP ** changed : True ----------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv2(config)#snmp-server location BJQYT
C8Kv2(config)#snmp-server contact cq_bomb
C8Kv2(config)#snmp-server community qytangro RO
C8Kv2(config)#snmp-server community qytangrw RW
C8Kv2(config)#end
C8Kv2#
---- 第四步.1:读取路由器Logging模板 ** changed : False ----------------------------------- INFO
logging trap debugging
    logging host 10.10.1.205

---- 第四步.2:配置路由器Logging ** changed : True -------------------------------------- INFO
configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
C8Kv2(config)#logging trap debugging
C8Kv2(config)#    logging host 10.10.1.205
C8Kv2(config)#
C8Kv2(config)#end
C8Kv2#
^^^^ END 配置路由器 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
配置ASA防火墙************************************************************************
* asa1 ** changed : True *******************************************************
vvvv 配置ASA防火墙 ** changed : False vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv INFO
---- 第一步.1: 读取ASA接口配置模板 ** changed : False ------------------------------------- INFO
    interface GigabitEthernet0/0
          ip address 202.100.1.254 255.255.255.0
          nameif Outside
          security-level 0
          no shutdown
    interface GigabitEthernet0/1
          ip address 10.1.1.254 255.255.255.0
          nameif Inside
          security-level 100
          no shutdown

---- 第一步.2: 配置ASA接口 ** changed : True ------------------------------------------ INFO
 configure terminal
ASA(config)#      interface GigabitEthernet0/0
ASA(config-if)#           ip address 202.100.1.254 255.255.255.0
ASA(config-if)#           nameif Outside
ASA(config-if)#           security-level 0
ASA(config-if)#           no shutdown
ASA(config-if)#     interface GigabitEthernet0/1
ASA(config-if)#           ip address 10.1.1.254 255.255.255.0
ASA(config-if)#           nameif Inside
ASA(config-if)#           security-level 100
ASA(config-if)#           no shutdown
ASA(config-if)# 
ASA(config-if)#  end
ASA# 
---- 第二步.1: 读取ASA路由配置模板 ** changed : False ------------------------------------- INFO
    route Outside 0.0.0.0 0.0.0.0 202.100.1.1

---- 第二步.2: 配置ASA路由 ** changed : True ------------------------------------------ INFO
 configure terminal
ASA(config)#      route Outside 0.0.0.0 0.0.0.0 202.100.1.1
ASA(config)# 
ASA(config)#  end
ASA# 
---- 第三步.1: 读取Object, Static PAT和ACL的配置模板 ** changed : False ------------------- INFO
    object network Nginx
        host 10.1.1.100
                    nat (Inside,Outside) static 202.100.1.100 service tcp 80 80
            access-list outside_control extended permit tcp any object Nginx eq 80
        access-group outside_control in interface Outside
---- 第三步.2: 配置ASA Object, Static PAT和ACL ** changed : True --------------------- INFO
 configure terminal
ASA(config)#      object network Nginx
ASA(config-network-object)#         host 10.1.1.100
ASA(config-network-object)#                     nat (Inside,Outside) static 202.100.1.100 service tcp 80 80
WARNING: Pool (202.100.1.100) overlap with existing pool.
WARNING: mapped-address 202.100.1.100/80 overlaps with existing static NAT in Section 3, rule 1.
ASA(config-network-object)#             access-list outside_control extended permit tcp any object Nginx eq 80
ASA(config)#         access-group outside_control in interface Outside
ASA(config)#  end
ASA# 
---- 第四步.1: 读取ASA SNMP配置模板 ** changed : False ---------------------------------- INFO
snmp-server location BJQYT
snmp-server contact cq_bomb
snmp-server community qytangro
    snmp-server host MGMT 10.10.1.205 community qytangro version 2c

---- 第四步.2: 配置ASA SNMP ** changed : True --------------------------------------- INFO
 configure terminal
ASA(config)#  snmp-server location BJQYT
ASA(config)# snmp-server contact cq_bomb
ASA(config)# snmp-server community qytangro
ASA(config)#     snmp-server host MGMT 10.10.1.205 community qytangro version 2c
ASA(config)# 
ASA(config)#  end
ASA# 
---- 第五步.1: 读取ASA Logging配置模板 ** changed : False ------------------------------- INFO
    logging enable
    logging trap debugging
            logging host MGMT 10.10.1.205
    
---- 第五步.2: 配置ASA Logging ** changed : True ------------------------------------ INFO
 configure terminal
ASA(config)#      logging enable
ASA(config)#     logging trap debugging
ASA(config)#             logging host MGMT 10.10.1.205
ASA(config)# 
ASA(config)#  end
ASA# 
^^^^ END 配置ASA防火墙 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(.venv) [root@rocky-linux-1 open_source_software_1_2_Nornir]# 
```
