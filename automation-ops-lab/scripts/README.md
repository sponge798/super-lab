# Scripts

## Python

| 脚本 | 用途 | 示例 |
| --- | --- | --- |
| `ping_assets.py` | 批量 ping 资产并生成 Markdown 报告 | `python .\scripts\python\ping_assets.py --input .\samples\assets.csv` |
| `api_health_check.py` | 检查 HTTP API 可用性 | `python .\scripts\python\api_health_check.py https://example.com` |
| `parse_logs.py` | 统计日志关键字 | `python .\scripts\python\parse_logs.py .\reports\example.log` |
| `generate_report.py` | 汇总资产和 API 检查结果 | `python .\scripts\python\generate_report.py` |

Python 脚本统一使用标准库，便于在本机、WSL2 或 Linux 服务器上运行。

## 学习顺序

1. `ping_assets.py`：理解资产 CSV、批量巡检、Markdown 报告。
2. `api_health_check.py`：理解接口可用性、状态码、超时。
3. `parse_logs.py`：理解日志关键字和故障线索。
4. `generate_report.py`：理解多份结果如何汇总成运维报告。
