---
笔记版本: "1.0"
创建时间: 2026-10-25
修订时间: 2026-10-25
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 Ansible简介

1、Ansible简介
1）Ansible 是新出现的自动化运维工具，基于 Python 开发，集合了众多运维工具（Puppet、CFengine、Chef、SaltStack）的优点，实现了批量系统配置、批量程序部署、批量运行命令等功能。
2）Ansible 是基于模块工作的，本身没有批量部署的能力。真正具有批量部署的是 ansible 所运行的模块，ansible 只是提供一种框架。

# 2 Ansible 组件

![[Pasted image 20261025170840.png]]

| 英文原文                                                       | 中文翻译 / 说明                    |
| ---------------------------------------------------------- | ---------------------------- |
| Ansible supports different types of connections            | Ansible 支持多种类型的连接方式          |
| hosts                                                      | 主机清单（存储被管理设备的地址、分组信息）        |
| management node                                            | 管理节点（Ansible 的控制端，下发指令的核心主机） |
| playbooks                                                  | 剧本（Ansible 的自动化任务编排文件）       |
| modules                                                    | 模块（执行具体运维操作的功能单元）            |
| local                                                      | 本地连接（管理节点在本机执行任务）            |
| SSH                                                        | SSH 协议连接（Ansible 默认的远程管理方式）  |
| 0mq（ZeroMQ）                                                | 零消息队列（高性能消息通信总线，一种远程通信模式）    |
| node                                                       | 节点（被 Ansible 管理的目标设备 / 主机）   |
| 0mq listener is launched on nodes automatically by Ansible | 0mq 监听器由 Ansible 自动在目标节点上启动  |
| Ansible talks to nodes over 0mq message bus                | Ansible 通过 0mq 消息总线与目标节点进行通信 |

## 2.1 Ansible 管理端四大核心组件

- **主机清单（hosts）**：定义所有被管理节点的 IP、主机名、分组规则，是 Ansible 批量操作的目标范围依据，支持按业务、环境等维度对设备分组。
- **管理节点（management node）**：Ansible 的控制中枢，负责读取剧本、调用模块、向目标节点下发任务，是整个自动化体系的操作入口。
- **剧本（playbooks）**：用 YAML 格式编写的自动化任务编排文件，可定义多步骤、多主机的复杂运维流程，实现任务的复用、标准化与版本化管理。
- **模块（modules）**：执行具体操作的功能单元（如复制文件、安装软件、配置网络），是 Ansible 实际运维能力的载体，管理节点本身不具备执行能力。

## 2.2 Ansible 的三类连接模式

- **local 本地连接**：任务直接在管理节点本机执行，不涉及远程通信，常用于管理端本地的初始化、配置操作。
- **SSH 连接**：Ansible 最主流、默认的管理方式，基于系统原生 SSH 协议，无需在被管理节点安装额外客户端（无代理架构），适配绝大多数 Linux 主机与网络设备。
- **0mq（ZeroMQ）连接**：基于消息总线的高性能通信模式，适合大规模节点并发场景，相比 SSH 能降低管理端的连接开销，提升批量操作效率。

## 2.3 0mq 通信模式的工作逻辑

- Ansible 管理端通过 0mq 消息总线向批量节点下发指令；
- 目标节点上的 0mq 监听器由 Ansible 自动启动，负责接收消息并执行对应任务；
- 该模式是 Ansible 针对大规模设备场景的性能优化方案，弥补 SSH 单连接并发能力的不足。

# 3 Ansible架构

![[Pasted image 20261025181503.png]]

|英文原词|中文翻译 / 行业释义|
|---|---|
|Users|用户（操作 Ansible 的使用者）|
|Public / Private Cloud|公有云 / 私有云|
|CMDB|配置管理数据库（Configuration Management Database）|
|Inventory|主机清单 / 资产清单|
|Modules|功能模块|
|API|应用程序编程接口|
|Plugins|插件|
|Ansible Playbook|Ansible 剧本（任务编排文件）|
|Hosts|主机（被管理的服务器节点）|
|Networking|网络设备（被管理的交换机、路由器等网络节点）|

# 4 Ansible 丰富的网络相关模块

https://docs.ansible.com/ansible/latest/collections/index_module.html

## 4.1 IOS 模块（cisco.ios 模块集合）

https://docs.ansible.com/projects/ansible/latest/collections/index_module.html#cisco-ios

## 4.2 ASA 模块（cisco.asa 模块集合）

https://docs.ansible.com/projects/ansible/2.9/modules/list_of_network_modules.html
