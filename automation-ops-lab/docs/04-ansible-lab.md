# LinuxOps Ansible Lab

## 环境

- 控制节点：WSL2 Ubuntu 或 Linux VM。
- 被管节点：Ubuntu Server，开启 SSH。
- 实验网段：`192.168.56.0/24`。

## 常用命令

```bash
cd /mnt/d/AAA实验/automation-ops-lab

ansible-inventory -i ansible/inventory.ini --list
ansible -i ansible/inventory.ini linux -m ping
ansible-playbook -i ansible/inventory.ini ansible/playbooks/ping.yml
ansible-playbook -i ansible/inventory.ini ansible/playbooks/linux-check.yml
ansible-playbook -i ansible/inventory.ini ansible/playbooks/linux-init.yml --check
```

## Playbook

| 文件 | 用途 |
| --- | --- |
| `ping.yml` | 检查 Linux 节点连通性 |
| `linux-check.yml` | 检查磁盘、内存、端口 |
| `linux-init.yml` | 初始化时区、用户、基础工具 |
| `install-packages.yml` | 批量安装基础软件包 |
| `collect-inventory.yml` | 生成 Linux 主机信息片段 |

## 风险控制

- 修改类 playbook 先使用 `--check`。
- 生产环境不能直接跑全部主机。
- 密码、Token、密钥不写入仓库。
- 实验只使用脱敏 IP 和样例主机名。

## 面试表达

这个项目证明我能从单机脚本进入批量管理。Linux 通过 SSH 管理，Ansible 负责统一编排。项目关注幂等、分组、变量、执行范围和失败记录。
