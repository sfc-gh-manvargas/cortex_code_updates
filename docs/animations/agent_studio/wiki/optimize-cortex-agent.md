# optimize-cortex-agent

**Summary:** Uses completed evaluation results to suggest and test changes that improve the agent. It coordinates dataset, eval and instruction edits in a resumable loop (`state.json`). (Local CoCo file: `agent/optimize/SKILL.md`.)

## Phases
1. **Discovery** — snapshot the spec; if the agent is in production, work on a clone (`<AGENT>_OPT`).
2. **Dataset** — reuse or build ~15–20 questions ([[evaluation-dataset]]).
3. **Baseline** — eval run `opt_baseline_*`; bucket AC: Pass ≥ 0.80, Partial 0.40–0.79, Fail < 0.40. Split failures into **Category A** (agent instructions) and **Category B** (semantic view / generated SQL, handed off).
4. **Instruction improvements** — draft, iterate with the user, save a new `VERSION$N`, re-eval that version. Target mean AC > 0.70.
5. **Overfitting check** — flag eval-specific dates, entity names, thresholds, fixed counts.
6. **Generalize & validate** — re-eval; three-way comparison; no Pass may become a Fail. Target AC > 0.80. Publish only after an explicit yes.

## Guardrails
- Changes only `instructions.*`; never drops tools or tool_resources.
- Same dataset and metric scope for every run, so comparisons are valid.
- Not the same as semantic-view agentic optimization.

## Related
[[investigate-cortex-agent-evals]] · [[score-variance]]

## Sources
- raw/skill_agent_optimize_SKILL.md, raw/docs_cortex-agents-evaluations.md
