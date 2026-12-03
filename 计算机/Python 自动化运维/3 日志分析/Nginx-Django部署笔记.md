---
修订时间: 2026-12-01
创建时间: 2026-11-02
---
# 1 Nginx + Django 部署实操笔记（Rocky Linux 10）

> 目标：在 `192.168.31.209` 上用 Nginx 做反向代理，后端跑 Gunicorn + Django，浏览器访问 Nginx(80) 时返回 Django 页面。
> 实际完成时间：2026-11-02，远程系统 Rocky Linux 10.2 (Red Quartz)，Python 3.12.15。

---

## 1.1 一、整体架构

```
浏览器/客户端
    │  HTTP :80
    ▼
┌─────────────────────────┐
│  Nginx (192.168.31.209) │  ← 反向代理，监听 0.0.0.0:80
└─────────────┬───────────┘
              │ proxy_pass http://127.0.0.1:8000
              ▼
┌─────────────────────────┐
│  Gunicorn (3 workers)    │  ← 只监听 127.0.0.1:8000，不对外
└─────────────┬───────────┘
              │ WSGI
              ▼
┌─────────────────────────┐
│  Django 6.1 (mysite)     │  ← 业务页面
└─────────────────────────┘
```

为什么这样分层：
- **Nginx** 负责对外：静态文件、TLS、限流、日志、反向代理。
- **Gunicorn** 是 WSGI 容器，真正跑 Django 进程，多 worker 并发。
- Django 自带的 `runserver` 仅用于开发，**不能用于生产**。

---

## 1.2 二、连接远程主机

```bash
# 从 Windows PowerShell / 终端
ssh root@192.168.31.209
# 密码：g993242016.
```

登录后先确认系统版本：

```bash
cat /etc/os-release | head -3
# NAME="Rocky Linux"
# VERSION="10.2 (Red Quartz)"
python3 --version
# Python 3.12.15
```

---

## 1.3 三、安装依赖（Nginx + 编译工具）

```bash
dnf install -y nginx python3-pip python3-devel gcc
```

> Rocky/EL 系列默认仓库就带 nginx 1.26，无需加 EPEL。

---

## 1.4 四、创建 Django 项目（独立 venv）

```bash
mkdir -p /opt/django_nginx_demo
cd /opt/django_nginx_demo

# 创建虚拟环境（Rocky 10 自带 python3-venv 能力）
python3 -m venv .venv

# 升级 pip 并安装 Django + Gunicorn
./.venv/bin/pip install --upgrade pip
./.venv/bin/pip install django gunicorn

# 生成项目骨架（. 表示在当前目录生成 manage.py 和 mysite/）
./.venv/bin/django-admin startproject mysite .

# 检查项目是否健康
./.venv/bin/python manage.py check
# System check identified no issues (0 silenced).
```

此时目录结构：

```
/opt/django_nginx_demo/
├── .venv/                  # 虚拟环境
├── manage.py
└── mysite/
    ├── __init__.py
    ├── asgi.py
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

---

## 1.5 五、写一个简单首页

### 1.5.1 `mysite/views.py`

```python
from django.http import HttpResponse
from django.utils import timezone


def index(request):
    now = timezone.localtime().strftime("%Y-%m-%d %H:%M:%S")
    html = (
        "<!DOCTYPE html>"
        '<html lang="zh-CN"><head><meta charset="utf-8">'
        "<title>Django + Nginx Demo</title></head>"
        '<body style="font-family: sans-serif; max-width: 720px; margin: 60px auto;">'
        "<h1>Hello from Django + Nginx</h1>"
        "<p>这是 Django 返回的页面，由 Nginx 反向代理转发。</p>"
        "<ul>"
        f"<li>客户端 IP: {request.META.get('REMOTE_ADDR','-')}</li>"
        f"<li>当前服务器时间: {now}</li>"
        f"<li>Host: {request.get_host()}</li>"
        "</ul></body></html>"
    )
    return HttpResponse(html)
```

### 1.5.2 `mysite/urls.py`

```python
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("admin/", admin.site.urls),
]
```

### 1.5.3 修改 `mysite/settings.py`

生产环境必须改 `ALLOWED_HOSTS`，否则 Django 会返回 400：

```bash
sed -i 's/^ALLOWED_HOSTS = .*/ALLOWED_HOSTS = ["*"]/' mysite/settings.py
grep ALLOWED_HOSTS mysite/settings.py
# 28:ALLOWED_HOSTS = ["*"]
```

> 生产环境建议把 `"*"` 换成实际域名或 IP，例如 `["192.168.31.209", "demo.example.com"]`。

---

## 1.6 六、用 systemd 管理 Gunicorn

### 1.6.1 创建 `/etc/systemd/system/gunicorn-demo.service`

```ini
[Unit]
Description=Gunicorn daemon for Django Demo
After=network.target

[Service]
User=root
Group=root
WorkingDirectory=/opt/django_nginx_demo
ExecStart=/opt/django_nginx_demo/.venv/bin/gunicorn \
          --workers 3 \
          --bind 127.0.0.1:8000 \
          mysite.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

参数说明：
- `--workers 3`：一般取 `2 × CPU核数 + 1`，本机 2 核给 3 个足够。
- `--bind 127.0.0.1:8000`：**只监听本地回环**，不对外暴露，由 Nginx 转发。
- `mysite.wsgi:application`：指向 Django 自动生成的 WSGI 入口。

### 1.6.2 启动并设置开机自启

```bash
systemctl daemon-reload
systemctl enable --now gunicorn-demo
systemctl status gunicorn-demo --no-pager
# ● active (running) ...
```

### 1.6.3 自测 Gunicorn（不走 Nginx）

```bash
curl -i http://127.0.0.1:8000/
# HTTP/1.1 200 OK
# <h1>Hello from Django + Nginx</h1>
```

---

## 1.7 七、配置 Nginx 反向代理

### 1.7.1 站点配置 `/etc/nginx/conf.d/demo.conf`

```nginx
server {
    listen       80;
    server_name  _;

    access_log  /var/log/nginx/demo.access.log;
    error_log   /var/log/nginx/demo.error.log;

    location / {
        proxy_pass         http://127.0.0.1:8000;
        proxy_set_header   Host              $host;
        proxy_set_header   X-Real-IP         $remote_addr;
        proxy_set_header   X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header   X-Forwarded-Proto $scheme;
    }
}
```

关键点：
- `proxy_pass http://127.0.0.1:8000;`：把请求转给 Gunicorn。
- `Host` / `X-Real-IP` / `X-Forwarded-For` 这几个 header 必须传，否则 Django 拿到的客户端 IP 永远是 `127.0.0.1`，且 `request.get_host()` 会出错。

### 1.7.2 删除 Rocky 默认站点、校验并重载

```bash
# Rocky 默认 conf.d/default.conf 自带一个 server，会冲突，删掉
rm -f /etc/nginx/conf.d/default.conf

nginx -t        # 检查配置语法
systemctl enable --now nginx
systemctl restart nginx
systemctl status nginx --no-pager
# ● active (running)
```

### 1.7.3 SELinux：允许 Nginx 反代到本地端口

Rocky/CentOS 默认开启 SELinux，Nginx 默认**不能**主动连接 8000 端口，否则会 502：

```bash
setsebool -P httpd_can_network_connect 1
```

> `-P` 表示写入持久化，重启后仍生效。

### 1.7.4 防火墙（如 firewalld 正在运行）

```bash
firewall-cmd --permanent --add-service=http
firewall-cmd --reload
```

> 本机实测 `FirewallD is not running`，所以这一步实际没生效，但命令保留作笔记。

---

## 1.8 八、验证

### 1.8.1 服务器本地两层都测一遍

```bash
# 直接打 Gunicorn
curl -i http://127.0.0.1:8000/ | head -5
# HTTP/1.1 200 OK

# 打 Nginx
curl -i http://127.0.0.1:80/ | head -5
# HTTP/1.1 200 OK
```

### 1.8.2 从本地电脑（Windows）访问

浏览器打开：<http://192.168.31.209/>

或 PowerShell：

```powershell
Invoke-WebRequest http://192.168.31.209/ -UseBasicParsing
# StatusCode : 200
# Content 里能看到 "Hello from Django + Nginx"
```

实测返回：

```html
<h1>Hello from Django + Nginx</h1>
<p>这是 Django 返回的页面，由 Nginx 反向代理转发。</p>
<ul>
  <li>客户端 IP: 127.0.0.1</li>
  <li>当前服务器时间: 2026-11-02 05:02:09</li>
  <li>Host: 192.168.31.209</li>
</ul>
```

`Host: 192.168.31.209` 说明请求是经过 Nginx 转发过来的（直连 8000 时 Host 会是 `127.0.0.1:8000`）。

---

## 1.9 九、常用运维命令速查

```bash
# 查看/重启 Django 后端
systemctl status  gunicorn-demo
systemctl restart gunicorn-demo
systemctl stop    gunicorn-demo

# 查看/重启 Nginx
systemctl status  nginx
nginx -t                 # 改配置后先校验
systemctl reload  nginx  # 平滑重载，不断连接
systemctl restart nginx

# 看日志
journalctl -u gunicorn-demo -f          # Gunicorn 实时日志
tail -f /var/log/nginx/demo.access.log  # Nginx 访问日志
tail -f /var/log/nginx/demo.error.log   # Nginx 错误日志

# 改完 Django 代码后
cd /opt/django_nginx_demo
./.venv/bin/python manage.py check
systemctl restart gunicorn-demo        # Gunicorn 不会自动 reload 代码
```

---

## 1.10 十、新增的演示页面（2026-11-02 追加）

在原项目基础上扩了一组页面，全部通过 `http://192.168.31.209/` 访问：

| 路径 | 说明 | 实测 |
|---|---|---|
| `/` | 首页导航中心 | 200 |
| `/about/` | 技术栈版本表（OS / Python / Django / Nginx） | 200 |
| `/headers/` | 打印 Django 拿到的 WSGI 环境变量，验证 Nginx 注入的 `X-Real-IP` / `X-Forwarded-For` | 200 |
| `/status/` | 服务器实时状态：运行时长、CPU 核数、负载、内存、磁盘、Gunicorn worker 数 | 200 |
| `/api/now/` | 返回 JSON：服务器时间、客户端 IP、Host、Django 版本 | 200 |
| `/notexist/` | 故意访问不存在路径，看自定义 404 页 | 404 |

关键改动：
1. `mysite/views.py` 重写，加了一个公共 `_layout()` 函数统一导航栏和样式，再写 `index/about/headers/status/api_now/handler404` 六个视图。
2. `mysite/urls.py` 注册对应路由，并在文件末尾设置 `handler404 = views.handler404`。
3. `settings.py` 把 `DEBUG` 改为 `False`（**只有 DEBUG=False 时 Django 才会真的调用 `handler404`**，DEBUG 下访问不存在路径会显示黄色调试页）。
4. 重启后端：`systemctl restart gunicorn-demo`。

`/api/now/` 实测返回：

```json
{"server_time": "2026-11-02 05:55:39",
 "client_ip": "192.168.31.150",
 "host": "192.168.31.209",
 "django": "6.1.2"}
```

`client_ip` 是你本机真实局域网 IP，不是 `127.0.0.1`，这就是 Nginx 配置里
`proxy_set_header X-Real-IP $remote_addr;` 起的作用。

---

## 1.11 十一、目录与文件清单（最终态）

| 路径 | 作用 |
|---|---|
| `/opt/django_nginx_demo/` | 项目根目录 |
| `/opt/django_nginx_demo/.venv/` | Python 虚拟环境 |
| `/opt/django_nginx_demo/mysite/settings.py` | Django 配置（已改 ALLOWED_HOSTS） |
| `/opt/django_nginx_demo/mysite/views.py` | 首页视图 |
| `/opt/django_nginx_demo/mysite/urls.py` | 路由 |
| `/etc/systemd/system/gunicorn-demo.service` | Gunicorn 开机自启 |
| `/etc/nginx/conf.d/demo.conf` | Nginx 站点配置 |

---

## 1.12 十二、踩坑记录

1. **Django 400 Bad Request**：必改 `ALLOWED_HOSTS`。
2. **Nginx 502 Bad Gateway**：99% 是 Gunicorn 没起来 / SELinux 没放行 / 端口写错。
   - 先 `curl 127.0.0.1:8000` 看 Gunicorn 通不通；
   - 再 `getenforce` 看 SELinux 是否 Enforcing，是就 `setsebool -P httpd_can_network_connect 1`。
3. **Django 里看到的客户端 IP 永远是 127.0.0.1**：Nginx 配置里漏了 `proxy_set_header X-Real-IP $remote_addr;`。
4. **改完 Django 代码页面没变化**：Gunicorn 不会自动加载，必须 `systemctl restart gunicorn-demo`。
5. **Nginx 报 conflicting server name "_"**：`/etc/nginx/nginx.conf` 主文件里自带一个默认 server，和 `conf.d/*.conf` 冲突。实测不影响请求，但要消除 warning 可把主配置里的 `server { listen 80 default_server; ... }` 段注释掉。
