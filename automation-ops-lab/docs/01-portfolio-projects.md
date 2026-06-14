# 三个作品集项目

## 1. OpsHealth-Python-Lab

定位：你的第一个自动化运维项目。

功能：

- 从 `samples/assets.csv` 读取实验资产。
- 批量 ping 主机，生成 Markdown 报告。
- 检查 HTTP 服务可用性，生成 JSON 报告。
- 解析日志关键字，生成日志摘要。
- 汇总资产和 API 检查结果。

简历表达：

> 使用 Python 实现主机与接口巡检工具，支持读取资产 CSV、批量 ping 主机、检查 HTTP 服务可用性、分析日志关键字，并输出 Markdown/JSON 报告，用于模拟 Linux/云运维中的日常巡检和故障发现流程。

## 2. LinuxOps-Ansible-Lab

定位：从单机脚本升级到批量管理。

功能：

- 使用 inventory 管理多台 Linux 实验主机。
- 批量 ping Linux 节点。
- 批量检查磁盘、内存、端口。
- 批量安装基础工具。
- 渲染 Linux inventory 报告。

简历表达：

> 基于 Ansible 构建 Linux 批量巡检与初始化方案，支持 inventory 分组、变量管理、playbook 编排、巡检结果输出和失败定位，训练自动化运维中的批量管理能力。

## 3. Mini-SRE-Observability-Platform

定位：从自动化运维过渡到 SRE 思维。

功能：

- 使用 Docker Compose 部署 Prometheus、Grafana、Uptime Kuma、node_exporter。
- 监控主机可用性、资源指标和服务端口。
- 设计基础告警规则。
- 通过停止容器模拟故障。
- 记录发现时间、恢复时间和 MTTR。

简历表达：

> 使用 Docker Compose 搭建轻量可观测性平台，覆盖主机资源、服务可用性和告警验证，完成故障注入、恢复复盘和 MTTR 记录，训练 SRE 基础能力。
