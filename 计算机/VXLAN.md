###### 一、诞生情况
1.虚拟机使用的MAC 地址和IP地址会出现冲突的情况
2.虚拟机迁移使用
3.解决vlan 使用问题
###### 二、VXLAN简介
1.VXLAN 就是最简单的VPN,封装方式为MAC in UDP方式封装.
2.VXLAN通过MAC in UDP的方式转发记录映射关系,Spine 执行路由转发
3.VNI:目的端口：4789
4.NVE：类似于CE,VXLAN 的边界
5.VTEP：就是NVE的一个IP地址.就是
6.VXLAN 就是vlan 表示 vlan id 
7.BD:Bridge Domain 桥域
