# investigate-cortex-agent-evals

**Summary:** Agent-studio sub-skill that inspects completed evaluation runs and finds issues in your configuration or data. (Local CoCo file: `agent/monitor/SKILL.md`.)

## Workflow (from the local skill)
1. **Gather** — agent FQN and run name; if unknown, list recent runs from `eval_root` spans in `SNOWFLAKE.LOCAL.GET_AI_OBSERVABILITY_EVENTS`.
2. **Run status** — records evaluated, metrics computed, first/last score time, failed scores; optionally `TASK_HISTORY` for `AI_EVALS_%` tasks.
3. **Infer state** — records > 0 → succeeded; 0 and no task rows → assume failed and read `GET_AI_OBSERVABILITY_LOGS` (ERROR/WARN): dataset permissions, missing grants, invalid config.
4. **Summary** — per-metric averages.
5. **Drill down** — lowest-scoring records, judge explanations, the trace for one record.

## What it tells apart
- **Configuration issues**: missing grants, no judge-model access (scores of 0), bad YAML, wrong agent version.
- **Data issues**: vague or wrong ground truth, missing `ground_truth_invocations`, thin coverage.
- **Agent issues**: real failures that feed [[optimize-cortex-agent]].

## Example prompts
- "How did my last eval run on SALES_AGENT do?"
- "Why did run opt_baseline have failed scores?"

## Related
[[inspect-results-snowsight-sql]] · [[cortex-agent-evaluations]]

## Sources
- raw/docs_cortex-agents-evaluations.md ("Inspect evaluation results with Cortex Code"), raw/skill_agent_monitor_SKILL.md
