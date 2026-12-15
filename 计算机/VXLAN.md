###### 一、诞生
情况
1.虚拟机使用的MAC 地址和IP地址会出现冲突的情况
2.虚拟机迁移使用
3.解决vlan 使用问题
4.【VXLAN零基础入门到精通教程，100分钟轻松搞定（浅显易懂）】 https://www.bilibili.com/video/BV1r1dzBnEKU/?p=2&share_source=copy_web&vd_source=ef246b06e696c4cb6e3a1cf382107553
###### 二、VXLAN简介
1.VXLAN 就是最简单的VPN,封装方式为MAC in UDP方式封装.
2.VXLAN通过MAC in UDP的方式转发记录映射关系,Spine 执行路由转发
3.VNI:目的端口：4789
4.NVE：类似于CE,VXLAN 的边界
5.VTEP：就是NVE的一个IP地址.就是
6.VXLAN 就是vlan 表示 vlan id 
7.BD:Bridge Domain 桥域
8.VAP: