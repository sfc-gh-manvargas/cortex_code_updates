# Cortex Agent evaluations

**Summary:** Batch evaluations of native Cortex Agents (Snowsight Evaluations tab, `EXECUTE_AI_EVALUATION`, or CoCo). Each dataset input is re-run against one pinned agent version and scored with [[gpa-metrics]].

## Key facts
- Start paths: CoCo (`evaluate-cortex-agent` / `agent/eval`), Snowsight (Create evaluation run), SQL `CALL EXECUTE_AI_EVALUATION('START'|'STATUS'|'CANCEL'|'DELETE', OBJECT_CONSTRUCT('run_name','run-1'), '@stage/config.yaml')`.
- Every run targets exactly one agent version (committed version, alias, or LIVE).
- Each input = one turn = one trace of spans (planning, tools, response).
- Access: a Cortex user database role, `EXECUTE TASK ON ACCOUNT`, USAGE on agent and data schemas, MONITOR/OWNERSHIP on the agent, and access to the judge models. Missing judge-model access returns scores of 0 with no actionable error.
- Can be scheduled from a Task.

## Related
[[evaluation-dataset]] · [[investigate-cortex-agent-evals]] · [[inspect-results-snowsight-sql]] · [[score-variance]]

## Sources
- raw/docs_cortex-agents-evaluations.md
