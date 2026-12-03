---
笔记版本: "1.0"
创建时间: 2026-11-01
修订时间: 2026-11-01
笔记作者: 高宇
邮箱: 993242016@qq.com ，gaoyu2014@163.com
标签: 
---
# 1 项目介绍：使用 gNMIc、Prometheus、Grafana 监控 Cisco C9800
## 1.1 项目说明文档

project_introduction.md

## 1.2 docker-compose.yml文件

docker-compose.yml
```yml
services:
  gnmic:
    image: ghcr.io/openconfig/gnmic:0.46.0
    command: subscribe --config /app/gnmic.yaml
    ports:
      - "9804:9804"
    volumes:
      - ./gnmic.yaml:/app/gnmic.yaml:ro
      - ./cert:/app/cert:ro
    networks:
      - gnmi_net
    restart: unless-stopped

  prometheus:
    image: prom/prometheus:v3.11.3
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus-data:/prometheus
    depends_on:
      - gnmic
    networks:
      - gnmi_net
    restart: unless-stopped

  grafana:
    image: grafana/grafana:11.1.1
    user: root
    ports:
      - "3000:3000"
    volumes:
      - grafana-data:/var/lib/grafana
      - ./grafana/provisioning:/etc/grafana/provisioning:ro
      - ./grafana/dashboards:/var/lib/grafana/dashboards:ro
    environment:
      GF_SECURITY_ADMIN_USER: admin
      GF_SECURITY_ADMIN_PASSWORD: Cisc0123
      GF_USERS_ALLOW_SIGN_UP: "false"
    depends_on:
      - prometheus
    networks:
      - gnmi_net
    restart: unless-stopped

networks:
  gnmi_net:
    driver: bridge

volumes:
  prometheus-data:
  grafana-data:
```

## 1.3 docker-compose.yml相关文件

gnmic.yaml
```yaml
username: admin
password: Cisc0123
tls-ca: /app/cert/ca.cer
encoding: json_ietf
log: true

targets:
  # 目标设备定义（可配置多个设备，按名称区分）
  C9800:
    # 设备 gNMI Server 地址，格式为 IP:PORT
    # 当前端口 9339 为设备侧 gNMI 监听端口
    address: 192.168.31.14:9339

subscriptions:
  # 接口计数器订阅：用于后续在 Prometheus/Grafana 中计算接口速率
  interface-counters:
    paths:
      # 接口统计计数器（包含 in/out octets 等字段）
      - /interfaces/interface/state/counters
    # 订阅模式：stream 表示持续接收更新
    mode: stream
    # stream 细分模式：sample 表示按固定周期采样
    stream-mode: sample
    # 采样周期：每 10 秒采集一次
    sample-interval: 10s

  # CPU 订阅：采集设备组件 CPU 利用率
  cpu:
    paths:
      # 设备组件 CPU 利用率状态路径
      - /components/component/cpu/utilization/state
    mode: stream
    stream-mode: sample
    sample-interval: 10s

  # 内存订阅：采集系统内存状态
  memory:
    paths:
      # 系统内存状态路径（physical/reserved 等）
      - /system/memory/state
    mode: stream
    stream-mode: sample
    sample-interval: 10s

outputs:
  # Prometheus 拉取型输出（pull 模式）
  prom-pull:
    # 输出类型：prometheus 表示把订阅数据转成 Prometheus 指标格式
    type: prometheus
    # gNMIc 在容器内监听的指标端口（Prometheus 从此处抓取）
    listen: :9804
    # 指标暴露路径
    path: /metrics
    # 指标过期时间：超过该时间未更新的指标会被清理
    expiration: 60s
    # 指标名前缀，便于在 PromQL 中统一检索
    metric-prefix: gnmic
    # 是否在指标名中追加订阅名（如 cpu/memory/interface-counters）
    append-subscription-name: true
    # 使用 gNMIc 本地时间戳覆盖设备原始时间戳，便于时序对齐
    override-timestamps: true
    # 把字符串字段转为标签（label），便于按 source/interface_name 等维度过滤
    strings-as-labels: true
```

prometheus.yml
```yaml
global:
  scrape_interval: 10s
  evaluation_interval: 10s

scrape_configs:
  - job_name: gnmic
    static_configs:
      - targets:
          - gnmic:9804
```

## 1.4 拉起容器

1、进入docker-compose.yml目录
```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmic_prometheus_grafana
```

2、拉取gnmic、prometheus、grafana容器
```
(.venv) [root@rocky-linux-1 gnmic_prometheus_grafana]# docker compose up -d
[+] up 4/4
 ✔ Network gnmic_prometheus_grafana_gnmi_net       Created                                                                                                                                            0.0s
 ✔ Container gnmic_prometheus_grafana-gnmic-1      Started                                                                                                                                            0.3s
 ✔ Container gnmic_prometheus_grafana-prometheus-1 Started                                                                                                                                            0.3s
 ✔ Container gnmic_prometheus_grafana-grafana-1    Started                                                                                                                                            0.5s
(.venv) [root@rocky-linux-1 gnmic_prometheus_grafana]# 
```

3、查看拉起的gnmic、prometheus、grafana容器
```
(.venv) [root@rocky-linux-1 gnmic_prometheus_grafana]# docker ps
CONTAINER ID   IMAGE                             COMMAND                  CREATED         STATUS         PORTS                                         NAMES
76a272eb12fd   grafana/grafana:11.1.1            "/run.sh"                4 minutes ago   Up 4 minutes   0.0.0.0:3000->3000/tcp, [::]:3000->3000/tcp   gnmic_prometheus_grafana-grafana-1
bab168e9108b   prom/prometheus:v3.11.3           "/bin/prometheus --c…"   4 minutes ago   Up 4 minutes   0.0.0.0:9090->9090/tcp, [::]:9090->9090/tcp   gnmic_prometheus_grafana-prometheus-1
5dc7a20aef1f   ghcr.io/openconfig/gnmic:0.46.0   "/app/gnmic subscrib…"   4 minutes ago   Up 4 minutes   0.0.0.0:9804->9804/tcp, [::]:9804->9804/tcp   gnmic_prometheus_grafana-gnmic-1
(.venv) [root@rocky-linux-1 gnmic_prometheus_grafana]# 
```

## 1.5 浏览器访问grafana

1、浏览器访问grafana
http://grafana.qytopensource.com:3000/
admin
Cisc0123

![[Pasted image 20261101210413.png]]

## 1.6 浏览器访问prometheus

1、浏览器访问prometheus
http://192.168.31.208:9090/
admin
Cisc0123

![[Pasted image 20261101210505.png]]

## 1.7 prometheus中查看C9800的cpu信息

gnmic_cpu_components_component_cpu_utilization_state_instant

![[Pasted image 20261101210637.png]]

## 1.8 prometheus中查看C9800的接口统计

gnmic_interface_counters_interfaces_interface_state_counters_in_octets

![[Pasted image 20261101210903.png]]

## 1.9 prometheus中查看C9800的接口统计（基于接口过滤）

gnmic_interface_counters_interfaces_interface_state_counters_in_octets{instance="gnmic:9804", interface_name="GigabitEthernet1"}

![[Pasted image 20261101211128.png]]

## 1.10 grafana怎么计算cpu利用率？

prometheus中查询条件，相比influxDB，语法很简单。
prometheus也是一个时序型数据库。

![[Pasted image 20261101211401.png]]

# 2 清理实验环境

```
cd /root/study/NetDevOps/opensourcesoftware-2026/open_source_software_2_1_telegraf_influxdb_grafana/MDT(gnmi,gnoi)/gnmic_prometheus_grafana
docker compose down
```
