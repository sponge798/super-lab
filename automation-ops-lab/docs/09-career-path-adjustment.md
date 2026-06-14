# 路线调整：Python/Linux 主线

## 结论

本仓库主线已经调整为：

```text
桌面运维背景
-> Linux 运维
-> Python 自动化运维
-> 云运维 / 自动化运维
-> Docker + 监控
-> Kubernetes / SRE
-> AI 基础设施运维
```

不做桌面脚本项目，不做业务系统开发项目。

## 为什么这样改

你当前工作能接触到的是桌面运维支持，但接触不到业务代码和业务系统开发。为了让学习能落地，项目必须满足三个条件：

- 不依赖公司权限。
- 能在个人电脑或实验 VM 复现。
- 招聘岗位能看懂价值。

所以第一阶段选择 Python、Linux、Docker、监控和 Ansible。

## 学习比例

| 技术 | 比例 | 目标 |
| --- | ---: | --- |
| Linux | 30% | 会 SSH、服务、日志、端口、磁盘、进程 |
| Python | 30% | 会巡检、API 检查、日志分析、报告生成 |
| Docker + 监控 | 20% | 会部署服务、看日志、做可用性监控 |
| Ansible | 15% | 会批量检查和初始化 Linux 主机 |
| Kubernetes/SRE | 5% | 先理解概念，6 个月后再深入 |

## 岗位关键词

优先搜索：

```text
Linux运维工程师
云运维工程师
系统运维工程师
自动化运维工程师
运维工程师
技术支持工程师 Linux方向
```

后续再搜索：

```text
DevOps工程师
SRE工程师
云原生运维
平台运维工程师
```

## 简历定位

不要写成：

```text
只会桌面支持
```

要写成：

```text
桌面运维工程师，正在建设 Python + Linux + Docker + Ansible 自动化运维作品集，关注主机巡检、接口可用性检查、日志分析、批量运维和服务可观测性。
```

## 当前第一任务

只做这一件事：

```bash
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md
```

跑通、看懂、复盘。
