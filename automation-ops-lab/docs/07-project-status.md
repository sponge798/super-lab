# Project Status

## 已完成

- Python 主机巡检脚本。
- Python API 健康检查脚本。
- Python 日志关键字分析脚本。
- Python 汇总报告脚本。
- Linux-only Ansible inventory、变量、playbook 和模板。
- Docker Compose 监控栈。
- AI-SRE 学习路线、验收清单、面试稿。

## 当前可演示内容

```bash
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md
python .\scripts\python\api_health_check.py https://example.com --output .\reports\api-health.json
python .\scripts\python\generate_report.py --assets .\samples\assets.csv --api-health .\reports\api-health.json --output .\reports\ops-summary.md
```

## 待补强

- 安装 Docker Desktop 后运行监控栈并截图。
- 在 WSL2/Ubuntu 中安装 Ansible 后连接 Linux 实验 VM。
- 补充 Grafana 仪表盘截图。
- 补充一次故障演练记录。
- 开始学习云服务器部署。
