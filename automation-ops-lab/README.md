# Automation Ops Lab

面向 22 岁跨境电商桌面运维工程师的自动化运维学习仓库。主线只保留 Python、Linux、Docker、监控、Ansible、云运维、Kubernetes/SRE，不走桌面脚本路线。

## 目标

- 6 个月内形成可投 Linux 运维、云运维、自动化运维的作品集。
- 12 个月内具备向 DevOps/SRE 入门岗位迁移的基础。
- 用真实工程标准训练脚本能力：参数、日志、异常处理、README、样例输入输出。
- 所有数据均使用实验样例，不包含公司账号、IP、资产清单、截图或敏感配置。

## 学习路线

```text
桌面运维背景
-> Linux 运维
-> Python 自动化运维
-> 云运维 / 自动化运维
-> Docker + 监控
-> Kubernetes / SRE
-> AI 基础设施运维
```

核心竞争力：

```text
懂运维场景 + 会 Linux + 会 Python + 会 Docker/监控 + 会用 AI 提效 + 能验证 AI 生成的东西
```

## 作品集项目

| 项目 | 目的 | 主要技术 |
| --- | --- | --- |
| OpsHealth-Python-Lab | 把主机、接口、日志巡检自动化 | Python, CSV, JSON, Markdown |
| LinuxOps-Ansible-Lab | 批量管理 Linux 实验主机 | Ansible, SSH, Linux, YAML |
| Mini-SRE-Observability-Platform | 搭建轻量 SRE 可观测性平台 | Docker, Prometheus, Grafana, Uptime Kuma |

## 快速开始

```bash
cd D:\AAA实验\automation-ops-lab

# Python: 批量生成主机可达性报告
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md

# Python: 检查 HTTP 服务可用性
python .\scripts\python\api_health_check.py https://example.com --output .\reports\api-health.json
```

Linux/WSL2 中可继续执行：

```bash
cd /mnt/d/AAA实验/automation-ops-lab
ansible-inventory -i ansible/inventory.ini --list
docker compose -f docker/monitoring/docker-compose.yml config
```

## 仓库结构

```text
automation-ops-lab/
  docs/                 # 路线、实验记录、面试表达
  scripts/              # Python 运维脚本
  ansible/              # Linux inventory、变量、playbook、模板
  docker/               # Gitea、Uptime Kuma、监控栈
  samples/              # 脱敏样例数据
  reports/              # 本地生成报告，默认不提交
  screenshots/          # 项目截图
```

## 安全边界

- 不上传真实公司账号、密码、Token。
- 不上传公司资产表、内网 IP、拓扑或截图。
- 不打通家庭网络和公司网络。
- 修改类脚本必须先支持 dry-run 或等效开关。
- 先单机测试，再小范围测试，最后批量执行。

## 简历表达

> 基于桌面运维经验建设个人自动化运维作品集，覆盖 Python 主机/API/日志巡检、Linux 基础排障、Ansible Linux 批量巡检、Docker 监控栈部署和基础故障演练。项目强调参数化、日志、异常处理、报告输出和风险控制，能支撑从桌面运维向 Linux 运维、云运维、自动化运维和 SRE 方向迁移。
