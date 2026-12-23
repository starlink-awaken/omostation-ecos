---
type: ssot
last_updated: 2026-09-04
last-reviewed: 2026-12-23
owner: governance-team
lifecycle: entry
status: active
---

# AGENTS.md — ecos

> Scope: project-local developer guide for `ecos`.
> Workspace rules live in [`https://github.com/starlink-awaken/omostation/blob/main/AGENTS.md`](https://github.com/starlink-awaken/omostation/blob/main/AGENTS.md); project metadata lives in [`https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml`](https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml).

## Role

- Layer: L0
- Stack: Python / uv / pytest
- Responsibility: 协议层：SSB、MOF、L0 约束与治理规则

Do not copy volatile facts such as test counts, tool counts, service counts, ports, or current health into this file.

## Before Editing

1. Read this file and [`CLAUDE.md`](CLAUDE.md) when it exists.
2. Check `git status --short` inside this project and at the workspace root.
3. Read the specific source or tests you are about to change.
4. Prefer project-local commands and targeted tests.

## Commands

    ```bash
    uv sync
    uv run pytest "tests/" -q
    uv run ruff check "src/" tests/
    # MOF 动态约束与双平面事实治理 (ADR-0190 / ADR-0191 / ADR-0192)
    uv run ecos-constraint explain <rule_id>
    uv run ecos-constraint audit [path]
    uv run ecos-constraint documents sync-clients [--mode {install,check,render}]
    uv run ecos-constraint facts validate [path]
    uv run ecos-constraint patrol [--strict]
    ```

## Key Files

- `src/ecos/ssot/registry/L0-constraints.yaml`
- `src/ecos/ssot/mof/`
- `src/ecos/ssot/tools/`
- `src/ecos/l0/`

## Gotchas

- Dependabot 语言依赖分组仅含 minor/patch（`update-types`），跨大版本单独开 PR；`groups` 配 `patterns: ["*"]` 会绕过 `ignore` 的 semver-major 限制。

- `M1/M2/M3 节点数量以 ssot/mof 实际文件为准。`
- 新增约束要落注册表、工具和验证链，不能只改文档。
- `uv.lock` 跟踪入库，升级依赖后须连同 `uv.lock` 一起提交，并在提交前清理工作区无关改动。
- `observability` 指标与 trace 路径支持 `ECOS_HOME`、`WORKSPACE_ROOT` 环境变量覆盖；独立克隆或 worktree 下默认锚定当前 ecos 检出根，不写仓外目录。

## Verification

- Documentation-only changes: run `uv run --with "pyyaml" python "https://github.com/starlink-awaken/omostation/blob/main/bin/ssot/doc-ssot-lint.py" --json` from this project or from the workspace root.
- Code changes: run the narrowest relevant project test first, then broaden if shared contracts changed.
- Cross-layer behavior: verify the caller and the callee, not just the touched module.

## SSOT Pointers

- Workspace architecture: [`https://github.com/starlink-awaken/omostation/blob/main/ARCHITECTURE.md`](https://github.com/starlink-awaken/omostation/blob/main/ARCHITECTURE.md)
- Layer index: [`https://github.com/starlink-awaken/omostation/blob/main/LAYER-INDEX.md`](https://github.com/starlink-awaken/omostation/blob/main/LAYER-INDEX.md)
- Project metadata: [`https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml`](https://github.com/starlink-awaken/omostation/blob/main/docs/project-registry.yaml)
- Runtime state: [`https://github.com/starlink-awaken/omostation/blob/main/.omo/state/system.yaml`](https://github.com/starlink-awaken/omostation/blob/main/.omo/state/system.yaml)（运行态文件，未入库；按需用 `bin/gac/materialize-system-state.py` 物化）
- System index: [`https://github.com/starlink-awaken/omostation/blob/main/docs/SYSTEM-INDEX.md`](https://github.com/starlink-awaken/omostation/blob/main/docs/SYSTEM-INDEX.md) — 统一导航入口
- Projects index: [`https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-PROJECTS.md`](https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-PROJECTS.md) — 项目索引
- Tools index: [`https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-TOOLS.md`](https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-TOOLS.md) — 工具索引
- Knowledge index: [`https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-KNOWLEDGE.md`](https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-KNOWLEDGE.md) — 知识索引
- Agents index: [`https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-AGENTS.md`](https://github.com/starlink-awaken/omostation/blob/main/docs/INDEX-AGENTS.md) — Agent索引
