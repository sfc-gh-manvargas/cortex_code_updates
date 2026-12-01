# Inspecting results in Snowsight and SQL

**Summary:** The non-CoCo ways to read the same evaluation results.

## Snowsight (AI & ML » Agents » Evaluations)
- Trend charts (up to 10) per metric version, with change vs. the previous run.
- Runs listing: name, records, status, dataset, version, avg duration, metric columns.
- **Compare** up to three runs; "Hide unchanged metrics" isolates inputs that moved.
- Run overview → **View details** for error logs; per-row warnings for metric problems.
- Record details: Evaluation results, Thread details, Trace details.

## SQL
- `SNOWFLAKE.LOCAL.GET_AI_EVALUATION_DATA(db, schema, agent, 'CORTEX AGENT', run)` — full results.
- `SNOWFLAKE.LOCAL.GET_AI_RECORD_TRACE(db, schema, agent, 'CORTEX AGENT', record_id)` — one record's trace.
- `SNOWFLAKE.LOCAL.GET_AI_OBSERVABILITY_LOGS(db, schema, agent, 'CORTEX AGENT')` filtered on severity and run name — errors and warnings.

## Related
[[investigate-cortex-agent-evals]]

## Sources
- raw/docs_cortex-agents-evaluations.md
