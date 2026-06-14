# 第一个 Python 巡检脚本学习任务卡

目标不是背 Python 语法，而是理解：

```text
手工 ping 主机
-> 资产写进 CSV
-> Python 批量读取
-> 自动生成巡检报告
```

## 学习规则

- 先运行脚本，再读代码。
- 每次只改一个字段或一行输出。
- 每次改完都运行，看报告变化。
- 报错先记录原文，再问 AI 分析。

## 第 1 步：看资产表

打开：

```text
samples/assets.csv
```

你要看懂：

- `Name` 是主机名。
- `Address` 是 IP。
- `Role` 是用途。
- `Platform` 是系统类型。

## 第 2 步：运行脚本

```bash
cd D:\AAA实验\automation-ops-lab
python .\scripts\python\ping_assets.py --input .\samples\assets.csv --output .\reports\ping-report.md
```

## 第 3 步：理解代码

打开：

```text
scripts/python/ping_assets.py
```

只看这几块：

| 代码 | 意思 |
| --- | --- |
| `argparse` | 接收命令行参数 |
| `csv.DictReader` | 读取资产 CSV |
| `subprocess.run` | 调用系统 ping 命令 |
| `dataclass` | 保存每台主机的检查结果 |
| `write_markdown` | 生成 Markdown 报告 |

## 第 4 步：做 3 个小改动

1. 给报告增加一行 `Owner`。
2. 把超时时间改成 500ms 再运行。
3. 往 `samples/assets.csv` 新增一台实验主机。

## 第 5 步：验收问题

你要能回答：

1. 这个脚本解决什么问题？
2. 为什么要用 CSV 保存资产？
3. 为什么要输出 Markdown 报告？
4. 主机 ping 不通时，可能有哪些原因？
5. 如果 AI 生成了类似脚本，你会检查哪些风险？

## 面试表达

> 我用 Python 实现了一个主机巡检脚本，输入资产 CSV，批量检查主机可达性，并输出 Markdown 报告。这个项目让我理解了自动化运维从手工检查到脚本化、报告化的基本流程。
