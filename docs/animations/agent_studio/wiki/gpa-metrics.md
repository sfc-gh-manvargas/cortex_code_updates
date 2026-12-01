# GPA metrics (Goal → Plan → Action)

**Summary:** Snowflake judges the agent at every stage of its reasoning, not only the final answer, so you can see *where* it went wrong.

| Metric | Covers | Ground truth | Notes |
| --- | --- | --- | --- |
| Tool selection accuracy (TSA, preview) | Goal → Plan | `ground_truth_invocations` | Deterministic, no judge: matched / max(expected, actual) |
| Tool execution accuracy (TEA, preview) | Plan → Action | `ground_truth_invocations` | LLM judge on tool input/output; a missing expected tool scores 0 |
| Answer correctness (AC) | Action → Goal | `ground_truth_output` | Usually the most stable metric |
| Logical consistency (LC) | Whole loop | None (reference-free) | Consistency of instructions, planning, tool calls |
| Custom metrics | Your domain | Optional (`{{ground_truth}}`) | LLM prompt + scoring defined in YAML |

TSA/TEA currently score Cortex Analyst, Cortex Search, web_search, custom tools and agent_router.

Pin a metric **version**: different versions use different judges and aren't comparable.

## Related
[[evaluation-dataset]] · [[score-variance]]

## Sources
- raw/docs_cortex-agents-evaluations.md
