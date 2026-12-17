# ECOS 引导与使用手册

> L0 协议平面：MOF 元模型、L0 约束、动态约束治理与双平面事实治理。

## 这是什么

ECOS 定义并执行**架构约束**：哪些依赖方向允许、哪些结构被禁止。它把约束编译成可执行规则，
并提供解释、审计、预演、漂移检查等一整套工具.

## 安装

```bash
uv sync
```

## 快速开始

```bash
# 列出所有生效规则
uv run ecos-constraint list

# 解释某条规则
uv run ecos-constraint explain <rule_id>

# 静态扫描代码库违规
uv run ecos-constraint audit

# 预演一次工具调用参数是否合规
uv run ecos-constraint eval
```

## 命令参考（`ecos-constraint`）

| 子命令 | 用途 |
|---|---|
| `list` | 列出所有编译生效的规则 |
| `explain <rule>` | 解释规则动机与合规范式 |
| `audit [path]` | 静态扫描架构违规 |
| `eval` | 预演评估工具调用参数是否合规 |
| `drift` | 检查 SSOT 规则与派生产物一致性 |
| `guardrail` | 生成可注入 System Prompt 的约束块 |
| `documents` | 双平面治理（ADR-0191） |
| `facts` | 领域事实 Schema 校验（ADR-0192） |
| `policy` | Policy-as-Code 规则引擎（ADR-0193） |
| `pitfall` | 架构避坑知识库（ADR-0194） |
| `intent` | 自然语言意图 → 工程规格（ADR-0195） |
| `patrol` | 巡检 |

其他入口：`ecos-dashboard` · `ecos-scheduler` · `ecos-watchdog` · `mof-contract-lint` · `mof-contract-agent`。

## 示例

- [`../examples/ecos_constraint_demo.sh`](../examples/ecos_constraint_demo.sh) —— 规则清单 + 违规扫描。

## 常见任务

| 想做 | 命令 |
|---|---|
| 看有哪些约束 | `ecos-constraint list` |
| 判断某个依赖是否合规 | `ecos-constraint audit` |
| 给 Agent 生成约束提示 | `ecos-constraint guardrail` |

## 延伸阅读

- [README.md](../README.md) · [docs/ARCHITECTURE.md](ARCHITECTURE.md)
