# Mini SRE Observability Platform

## 目标

用 Docker Compose 搭建轻量可观测性平台，练习主机监控、服务探测、告警规则和故障复盘。

## 组件

| 组件 | 端口 | 用途 |
| --- | ---: | --- |
| Prometheus | 9090 | 指标采集和告警规则 |
| Grafana | 3000 | 可视化仪表盘 |
| node_exporter | 9100 | 主机指标导出 |
| Uptime Kuma | 3001 | HTTP/TCP 可用性探测 |

默认 Grafana 账号密码为 `admin/admin`，仅用于本地实验。

## 启动

```bash
cd /mnt/d/AAA实验/automation-ops-lab/docker/monitoring
docker compose up -d
docker compose ps
```

访问：

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000
- Uptime Kuma: http://localhost:3001

## 故障演练

停止 node_exporter：

```bash
docker stop lab-node-exporter
```

记录：

- 故障开始时间：
- 监控发现时间：
- 恢复时间：
- MTTR：
- 复盘结论：

恢复：

```bash
docker start lab-node-exporter
```

## 面试表达

这个项目让我从“问题出现后处理”转向“通过指标提前发现问题”。Prometheus 负责指标采集，Grafana 负责展示，Uptime Kuma 做可用性探测。故障演练记录发现时间、恢复时间和 MTTR，用来证明监控不是只搭起来，而是真的能辅助排障。
