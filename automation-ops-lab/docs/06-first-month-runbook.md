# 第一个月执行手册

## 第 1 周：Linux 运维基础

目标：

```text
知道服务器问题通常从服务、日志、端口、磁盘、内存、进程开始查。
```

重点命令：

```bash
ssh
scp
systemctl
journalctl
df -h
free -h
ps aux
ss -lntp
curl
grep
find
tar
```

验收：

- 能说出 `df -h` 查什么。
- 能说出 `free -h` 查什么。
- 能说出 `ss -lntp` 查什么。
- 能说出 `journalctl` 查什么。
- 能用 `curl -I https://example.com` 测试网站响应。

如果你还没有 WSL/Ubuntu，第 1 周先完成安装和基础命令认识，不要急着做复杂实验。

## 第 2 周：Python 主机巡检

目标：

```text
把手工 ping 主机变成自动巡检报告。
```

命令：

```bash
cd D:\AAA实验\automation-ops-lab
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md
```

验收：

- 看懂 `samples/assets.csv`。
- 看懂 `reports/ping-report.md`。
- 能解释为什么巡检结果要写成报告。

## 第 3 周：API 和日志巡检

目标：

```text
开始理解服务可用性和日志排查。
```

命令：

```bash
python .\scripts\python\api_health_check.py https://example.com --output .\reports\api-health.json
python .\scripts\python\generate_report.py --assets .\samples\assets.csv --api-health .\reports\api-health.json --output .\reports\ops-summary.md
```

补充任务：

- 准备一个样例日志文件。
- 运行 `parse_logs.py`。
- 记录你看到的 `ERROR`、`WARN`、`FAILED`。

## 第 4 周：复盘和表达

复盘模板：

```text
本周完成：
遇到问题：
解决方法：
下周计划：
可写进简历的一句话：
```

月底目标：

> 我能解释 Linux 基础巡检思路，并能用 Python 读取资产表，批量检查主机和接口，生成可展示的巡检报告。
