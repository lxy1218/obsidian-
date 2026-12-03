---
笔记版本: "1.0"
创建时间: 2026-11-02
修订时间: 2026-11-04
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 实战案例
## 1.1 拉起filebeat、elasticsearch、kibana容器

```
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# docker compose -f docker-compose-tls.yaml up -d
WARN[0000] /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_3_EFK_NetFlow/docker-compose-tls.yaml: the attribute `version` is obsolete, it will be ignored, please remove it to avoid potential confusion 
[+] up 5/5
 ✔ Network open_source_software_3_efk_netflow_qyt_net              Created                                                                                                                            0.0s
 ✔ Container open_source_software_3_efk_netflow-elasticsearch-1    Healthy                                                                                                                           27.1s
 ✔ Container open_source_software_3_efk_netflow-kibana-1           Healthy                                                                                                                           96.6s
 ✔ Container open_source_software_3_efk_netflow-filebeat-1         Started                                                                                                                           96.9s
 ✔ Container open_source_software_3_efk_netflow-filebeat-netflow-1 Started                                                                                                                            0.2s
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# 
```

```
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# docker ps
CONTAINER ID   IMAGE                                     COMMAND                  CREATED          STATUS                        PORTS                  NAMES
2e976b8c133b   elastic/filebeat:7.17.21                  "/usr/bin/tini -- /u…"   2 minutes ago    Up 37 seconds                 0.0.0.0:514->9001/udp, [::]:514->9001/udp                  open_source_software_3_efk_netflow-filebeat-1
ee8451fd9e92   docker.elastic.co/kibana/kibana:7.17.21   "/bin/tini -- /usr/l…"   2 minutes ago    Up About a minute (healthy)   0.0.0.0:5601->5601/tcp, [::]:5601->5601/tcp                  open_source_software_3_efk_netflow-kibana-1
c08fcebea4ab   elastic/elasticsearch:7.17.21             "/bin/tini -- /usr/l…"   2 minutes ago    Up 2 minutes (healthy)        0.0.0.0:9200->9200/tcp, [::]:9200->9200/tcp, 0.0.0.0:9300->9300/tcp, [::]:9300->9300/tcp   open_source_software_3_efk_netflow-elasticsearch-1
4cdc99d3acad   elastic/filebeat:7.17.21                  "/usr/bin/tini -- /u…"   12 minutes ago   Up 37 seconds                 0.0.0.0:2055->2055/udp, [::]:2055->2055/udp                  open_source_software_3_efk_netflow-filebeat-netflow-1
(.venv) [root@rocky-linux-1 open_source_software_3_EFK_NetFlow]# 
```

## 1.2 C8Kv1、C8Kv2时间配置

1、修改时区
```
! 把时区改成CST（北京时间UTC+8）
clock timezone CST 8
```

2、修改时间，为当前时间
```
clock set 16:35:50 Nov 2 2026 
```

3、查看时间
```
show clock
```

## 1.3 C8Kv1配置

```shell
flow record Qytang-Record
 match ipv4 source address
 match ipv4 destination address
 match ipv4 protocol
 match transport destination-port
 match transport source-port
 match interface input
 collect counter bytes

flow exporter Netflow-Exporter
 destination 192.168.31.208
 transport udp 2055
 template data timeout 30

flow monitor Monitor1
 exporter Netflow-Exporter
 record Qytang-Record
!
interface GigabitEthernet2
 ip flow monitor Monitor1 input
 ip flow monitor Monitor1 output
!
interface GigabitEthernet1
 ip flow monitor Monitor1 input
 ip flow monitor Monitor1 output
```

## 1.4 C8Kv2配置

```shell
flow record Qytang-Record
 match ipv4 source address
 match ipv4 destination address
 match ipv4 protocol
 match transport destination-port
 match transport source-port
 match interface input
 collect counter bytes

flow exporter Netflow-Exporter
 destination 192.168.31.208
 transport udp 2055
 template data timeout 30

flow monitor Monitor1
 exporter Netflow-Exporter
 record Qytang-Record
!
interface GigabitEthernet2
 ip flow monitor Monitor1 input
 ip flow monitor Monitor1 output
!
interface GigabitEthernet1
 ip flow monitor Monitor1 input
 ip flow monitor Monitor1 output
```

```
line vty 0 15
transport input all 
```

## 1.5 C8Kv1制造流量

1、制造ssh流量
多次执行
```
C8Kv1#exit
```

2、制造ping的icmp流量
```
C8Kv1#ping 192.168.31.12 repeat 9999
Type escape sequence to abort.
Sending 9999, 100-byte ICMP Echos to 192.168.31.12, timeout is 2 seconds:
.!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

3、制造telnet流量
```
C8Kv1#telnet 192.168.31.12
Trying 192.168.31.12 ... Open


User Access Verification

Username: admin
Password: 
C8Kv2#
```

4、制造ping的icmp流量
```
C8Kv2#ping 192.168.31.11 repeat 999
Type escape sequence to abort.
Sending 999, 100-byte ICMP Echos to 192.168.31.11, timeout is 2 seconds:
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
```

## 1.6 Kibana查看上报的流量

![[Pasted image 20261102154828.png]]

## 1.7 导入dashboard

export-final.ndjson

![[Pasted image 20261102155503.png]]

![[Pasted image 20261102163332.png]]
