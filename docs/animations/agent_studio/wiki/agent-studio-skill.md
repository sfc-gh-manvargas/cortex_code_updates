# agent-studio skill

**Summary:** `/agent-studio` is the CoCo entry point for Cortex Agents, semantic views and agent debugging. It routes to three domains; the agent domain has eleven operations.

## Routing
- **Semantic View** → create, edit, deploy, audit, VQRs, imports (Tableau, Power BI, OSI).
- **Agent** → Create, Edit, Test, Download, Upload, Connect to CoWork, Dataset, Eval, Audit, Monitor, Optimize.
- **Debug** → one failed request: reproduce on the live agent, diagnose from observability, fix, verify.

## Evaluation lifecycle inside the skill
1. **Dataset** (`agent/dataset`): synthetic, from production logs, or expand — see [[evaluation-dataset]].
2. **Eval** (`agent/eval`): `cortex agent-studio eval-write` → `eval-deploy` runs a native eval — see [[cortex-agent-evaluations]].
3. **Inspect** — [[investigate-cortex-agent-evals]] (local file `agent/monitor`).
4. **Optimize** — [[optimize-cortex-agent]].

## CLI used throughout
`agent-read`, `agent-write`, `agent-save`, `agent-publish`, `agent-deploy`, `eval-write`, `eval-read`, `eval-deploy`. Spec edits never use hand-written `ALTER AGENT ... SET SPECIFICATION`.

## Sources
- raw/skill_SKILL.md, raw/skill_agent_SKILL.md, raw/skill_debug_SKILL.md
