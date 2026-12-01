# Score variance across runs

**Summary:** A run re-invokes the agent and never replays a stored trace, so pinned versions can still produce different scores.

- Agent version pins the config; metric version pins the judge; nothing pins the trace.
- AC is usually stable; TSA/TEA/LC expose path variability. A TSA change means the tool calls changed.
- Before gating CI/CD, run the same dataset several times and gate on the normal range.
- Pin a committed agent version and name the orchestration model explicitly instead of `auto`.

## Related
[[gpa-metrics]] · [[optimize-cortex-agent]]

## Sources
- raw/docs_cortex-agents-evaluations.md ("Interpret score variance across runs")
