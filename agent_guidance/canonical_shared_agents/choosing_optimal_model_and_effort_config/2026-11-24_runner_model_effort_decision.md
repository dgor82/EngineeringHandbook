# Decision on model and reasoning effort for shared runners

| Runner | Model | Reasoning effort |
| --- | --- | --- |
| `test-runner` | GPT-6 Luna | Medium |
| `inspection-runner` | GPT-6 Luna | Medium |
| `code-explorer` | GPT-6.1 Terra | Low |

For tests and inspections, the parent chooses the command and scope. Luna’s job is to run it and accurately report the evidence the tool produces. For exploration, the parent supplies a question. The explorer must decide which code paths to follow, which conditions affect the answer and what evidence the caller needs. Terra Low gave the most complete, usable accounts of that behaviour.

## Rationale and interpretation of the benchmark

The 18-run benchmark tested Luna Low and High. Medium is a judgement call shared by the two command runners. Its quality and cost were not measured. [Full benchmark report](2026-11-24_runner_model_effort_benchmark.md)

**Test runner.** Both Luna settings reported the assertion failure accurately, including counts, the type mismatch and the source line. Both also recognised when compilation prevented tests from running and left counts unavailable. High won the benchmark’s price tie-break by 0.0071 illustrative credits across two tasks. Both reports were equally usable, so the trials give little reason to favour a particular Luna effort level.

**Inspection runner.** Both Luna settings reported every warning. When the requested SARIF was missing, both marked verification incomplete but also quoted zero findings from a genuine alternate file. The scoring rule required counts to remain unavailable. This explains the benchmark’s verdict: the error concerned which artefact could establish the result. Higher effort did not resolve it, and Terra never saw that task.

**Code explorer.** Terra Low alone delivered all seven required facts in the hub-filter trace, including a role-mismatch condition the other reports missed. On the cache task it cited the relevant code and covered four of six fact groups. The caller still had to verify how old cleanup protects a newer pending entry and whether a URL refresh preserves the picture revision. Those omissions explain the benchmark’s caution. Terra Low earns the default because its delivered answers left the least investigation for the caller.
