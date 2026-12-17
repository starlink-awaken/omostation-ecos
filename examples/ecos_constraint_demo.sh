#!/usr/bin/env bash
# ECOS 约束治理演示。
# 运行：cd omostation-ecos && uv run bash examples/ecos_constraint_demo.sh
set -euo pipefail

echo "== 1. 生效规则 =="
uv run ecos-constraint list

echo
echo "== 2. 取一条规则解释 =="
rule=$(uv run ecos-constraint list 2>/dev/null | head -1 || true)
if [ -n "$rule" ]; then uv run ecos-constraint explain "$rule" || true; fi

echo
echo "== 3. 静态扫描违规 =="
uv run ecos-constraint audit || echo "(发现违规时会列出处；退出码非 0)"

echo
echo "== 4. 生成 Agent 约束块 =="
uv run ecos-constraint guardrail | head -20 || true
