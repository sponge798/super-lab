# 现在从这里开始

如果你脑子很乱，只看这一页。不要同时打开很多文件。

## 总路线

你的学习路线固定为这一条：

```text
桌面运维背景
-> Linux 运维
-> Python 自动化运维
-> 云运维 / 自动化运维
-> Docker + 监控
-> Kubernetes / SRE
-> AI 基础设施运维
```

一句话：

```text
先会看 Linux 服务器问题，再用 Python 把巡检自动化。
```

## 现在不要学什么

现在不要学：

```text
Kubernetes
Terraform
复杂 CI/CD
Go/Java 后端开发
桌面脚本路线
```

这些以后会用到，但不是今天的任务。

## 第 1 阶段：Linux 基础

周期：1-2 个月。

目标：

```text
从“会修电脑”变成“能看服务器问题”。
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

你要能做到：

```text
查服务
查日志
查端口
查磁盘
查内存
查进程
登录远程服务器
```

## 今天唯一目标

今天只做一件事：

```text
理解 Linux 运维每天到底在查什么。
```

先不用急着写代码。

## 第 1 个 20 分钟：看懂检查对象

你先记住这 6 类问题：

| 问题 | 对应命令 |
| --- | --- |
| 服务有没有运行 | `systemctl status 服务名` |
| 日志有没有报错 | `journalctl -u 服务名` |
| 磁盘有没有满 | `df -h` |
| 内存够不够 | `free -h` |
| 进程在不在 | `ps aux` |
| 端口有没有监听 | `ss -lntp` |

这就是 Linux 运维最基本的巡检思路。

## 第 2 个 20 分钟：如果你有 WSL/Ubuntu

打开 Ubuntu/WSL，运行：

```bash
df -h
free -h
ps aux | head
ss -lntp
curl -I https://example.com
```

你只需要观察：

```text
哪个命令看磁盘？
哪个命令看内存？
哪个命令看进程？
哪个命令看端口？
哪个命令测试网站？
```

如果你现在还没有 WSL/Ubuntu，今天先跳过这一段，不要卡住。

## 第 3 个 20 分钟：运行第一个 Python 巡检脚本

回到项目目录：

```bash
cd D:\AAA实验\automation-ops-lab
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md
```

然后打开：

```text
reports/ping-report.md
```

你只需要看懂三件事：

```text
哪些主机可达
哪些主机不可达
报告是怎么展示结果的
```

## 为什么今天也跑 Python

因为长期路线是：

```text
Linux 基础 -> Python 自动化
```

但学习时需要快速看到成果。Python 巡检脚本的作用是让你提前看到：

```text
手工检查 -> 自动检查 -> 输出报告
```

所以不矛盾：

```text
Linux 是第一阶段基本功。
Python 是把基本功自动化的工具。
```

## 今天停止条件

完成下面三件事就停：

- 知道 Linux 运维主要查服务、日志、端口、磁盘、内存、进程。
- 跑一次 `ping_assets.py`。
- 打开 `reports/ping-report.md` 看懂结果。

不要继续开新课。
不要提前学 Kubernetes。
不要焦虑自己还不会很多东西。

## 明天再做

明天打开：

```text
docs/06-first-month-runbook.md
```

从第 1 周继续。
