# Evaluation dataset

**Summary:** A table with an input query (VARCHAR) and a ground truth (VARIANT), registered as a Snowflake Dataset.

## Ground truth keys
- `ground_truth_output` — a plain-language rubric with literal values, tolerances and exclusions (feeds AC).
- `ground_truth_invocations` — array of `{tool_name, tool_input?, tool_output?}` (feeds TSA/TEA); `[]` means no tool is expected.
- Unused keys are ignored; one VARIANT can drive several metrics.
- Use `PARSE_JSON` (not OBJECT_CONSTRUCT) so the column stays VARIANT.

## Building it with CoCo
`agent/dataset` sub-skill: generate synthetic queries from the agent config, import production queries from monitoring data, or expand an existing set. The optimize loop targets about 15–20 diverse questions, ~25% of them tool-routing.

## Related
[[gpa-metrics]] · [[optimize-cortex-agent]]

## Sources
- raw/docs_cortex-agents-evaluations.md, raw/skill_agent_dataset_SKILL.md, raw/skill_agent_optimize_SKILL.md
