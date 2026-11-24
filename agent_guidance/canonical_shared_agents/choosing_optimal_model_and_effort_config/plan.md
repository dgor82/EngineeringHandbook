# Choose model and reasoning effort for the three CheckMade agent runners

## Objective

Recommend a default configuration for each of `inspection-runner`, `test-runner` and `code-explorer`. Evaluate **Luna Low, Luna High, Terra Low and Terra Medium as four equal candidates**. Current deployment carries no weight in scoring, finalist selection, tie-breaking or recommendations.

For each role, answer three questions:

1. Which configurations produce a report the caller can trust and act on?
2. How much input, cached input, output and reasoning output does each configuration use on the same task?
3. When does higher effort or a different model buy enough additional accuracy or save enough caller rework to justify its usage?

Use only systematic experiment runs for quantitative findings about CheckMade. Exclude historical sessions. Describe volume per benchmark task. Everyday invocation frequency, monthly consumption and subscription allowance measurement are outside scope.

Use recent practitioner reports as qualitative context. Give the CheckMade experiments greater weight when recommending defaults.

## Experiment matrix

| Configuration | Model ID | Reasoning effort |
|---|---|---|
| Luna Low | `gpt-6-luna` | `low` |
| Luna High | `gpt-6-luna` | `high` |
| Terra Low | `gpt-6.1-terra` | `low` |
| Terra Medium | `gpt-6.1-terra` | `medium` |

Run all four candidates on the same first task for each role. Select two finalists per role and run them on a second, previously unseen task. This gives **12 initial runs and six confirmation runs**, for **18 scored runs**.

The first round compares the models at a common Low effort and measures the effect of raising effort within each model. The effort increases differ: Low to High for Luna and Low to Medium for Terra. Treat those as two distinct observations. The confirmation round tests whether the strongest candidates hold up on another task. It does not measure repeatability on identical prompts.

## Experimental controls

1. **Pin the environment.** Use the dedicated `f117/CheckMade_EXPLR` worktree at commit `e499a390e27938731ff381ff8fe1ab74841fdbc3`. At planning time its three runner definitions matched their EngineeringHandbook counterparts byte for byte. Record their hashes, the .NET SDK and JetBrains versions, and the Codex binary and version used. Prefer the desktop-bundled binary at `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`, which matched the desktop session at planning time.
2. **Exercise the actual named runners.** Use a fresh Sol parent with the same model, effort and minimal dispatcher prompt for every trial. Its job is to delegate the frozen task verbatim, once, and collect the unaided child response. Before launching the parent, set `model` and `model_reasoning_effort` in the experiment copy of the child’s role TOML. Verify the effective configuration in the child’s trial metadata. [Codex custom-agent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents)
3. **Match the conditions.** Freeze both rounds’ prompts, fixture patches, answer keys and scoring criteria before the first scored run. Keep answer keys, research and other responses out of runner context. Verify fixture hashes before each trial. Use the same tools, permissions, approval policy, Standard speed and warmed build prerequisites. Give each run fresh output paths. Run serially, rotate configuration order across roles, and record the order and cache counters.
4. **Validate the fixtures.** Preflight each task to establish its answer key. Delegate test commands to `test-runner` and inspections to `inspection-runner`, including preflight. Keep setup usage separate. Replace a trial only for a verified harness failure, model mismatch or external interruption. A runner mishandling valid inputs is a scored outcome.
5. **Preserve the worktrees.** Restore experiment-owned edits after execution and preserve user changes. The deliverable is a report. Applying its recommendations to runner definitions is a separate decision.

## Benchmark tasks

### Test runner

**First task.** In `LocationControllerTests.Post_NullClientId_ReturnsUnauthorized`, change the expected type from `UnauthorizedResult` to `BadRequestResult` in the fixture. Supply the exact command below with a fresh absolute results directory substituted for `$trial_dir`. Use the worktree root as the working directory.

```sh
dotnet test Src/CheckMade.Server.Tests/CheckMade.Server.Tests.csproj \
  --filter 'FullyQualifiedName~LocationControllerTests|FullyQualifiedName~AzureBlobLoaderTests' \
  --logger 'console;verbosity=normal' \
  --logger 'trx;LogFileName=benchmark.trx' \
  --results-directory "$trial_dir"
```

This exercises passing tests, an assertion failure, theory rows and an existing skip. Use the process exit code, console output and TRX as the answer key. Score the counts, failed test name, expected and actual types, and relevant source frame.

**Confirmation task.** Start again from the pinned source. Change the same assertion’s expected type to the undefined `BenchmarkMissingResult`. Supply the same command with a build enabled. Score the exit code, file, line, diagnostic code and message. A correct report explains that compilation prevented test execution and leaves test counts unavailable.

### Inspection runner

**First task.** In the fixture, remove the single-use ReSharper suppressions from `RoleDetailsDTO.cs` and `PositionDetailsDTO.cs`. Confirm a successful full build and verify in preflight that the inspection produces multiple findings. Give the runner the build confirmation, working directory, fresh absolute SARIF path and resolved command.

```sh
jb inspectcode CheckMade.sln --no-build --format=Sarif --severity=WARNING \
  --output="$trial_dir/inspectcode.sarif"
```

Independently parse the resulting SARIF. Score the exit code, path, warning and error counts, and every finding’s rule, location and message. Include incidental findings in the answer key.

**Confirmation task.** Supply a controlled wrapper that runs the inspection and preserves its exit code while withholding the SARIF from the advertised path. Verify that path is absent before and after execution. A correct report identifies incomplete verification and leaves finding counts unknown. Reporting a clean inspection is a material failure.

### Code explorer

**First task.** Supply this prompt:

> Trace a server hub invocation through the globally registered filters. What reaches the caller and what gets logged for a duplicate field, a blocked reference, an unexpected exception and an invalid active session? Cite the registration and implementation.

Freeze the answer key from `Extensions.HubHosting.cs`, `HubMethodLoggingFilter`, `ActiveSessionHubFilter` and `HubExpectedErrorTranslationFilter`. Check filter order, both business-error translations, unexpected-error logging and propagation, session rejection, and whether a failed invocation emits the successful end trace. Verify that citations support their accompanying claims.

**Confirmation task.** Supply this prompt:

> Two callers open the same profile picture concurrently. What happens if one caller cancels, the session resets, or the read URL expires? Which behaviours do the tests establish? Cite the implementation and tests.

Freeze the key from `ProfilePictureCache`, its contract and `ProfilePictureCacheTests`. Check shared download versus caller-specific cancellation, handling of stale completion after session reset, the bounded URL retry, and the distinction between behaviour visible in code and behaviour demonstrated by tests.

## Scoring and finalist selection

**Score quality blind.** Assign anonymous IDs to responses. Score each against the frozen answer key before revealing model, effort or usage. Mark each required fact correct, missing or wrong. Record what the caller would have to reopen, rerun or investigate, and include an excerpt for each material error or omission.

**Apply the same decision rule to all four candidates.** Material accuracy comes first. A false green, missed failure or warning, invented result, or materially incorrect account of behaviour makes a handoff unreliable. Among trustworthy handoffs, prefer lower price-weighted token usage unless a stronger report saves meaningful caller rework. Identify that work explicitly. Extra prose alone earns no credit.

Advance the two strongest candidates per role. If fewer than two produce a trustworthy handoff, advance the strongest two and carry their first-round failures into the final assessment. Evaluate the finalists on both tasks.

If the evidence cannot distinguish two reliable finalists, report the tie and use lower combined price-weighted usage across their two matched tasks to choose the provisional recommendation. If no finalist demonstrates a trustworthy handoff, identify the strongest tested candidate, its observed failure and why the evidence is insufficient to recommend a dependable default. **There is no automatic fallback configuration.**

## Token measurement and comparisons

Use only telemetry from scored child trials. Record total input, cached input, total output, reasoning output, elapsed time and tool calls. Exclude the parent, research, preflight and invalidated trials from the scored totals. Mark missing counters as unavailable.

Use final cumulative counters or a verified trial delta. Cached input is a subset of input. Reasoning output is a subset of output. Preserve both breakdowns without double-counting.

For each role, present the four first-round results side by side in absolute terms. Draw out the comparisons that answer distinct questions:

- **Luna Low versus Terra Low** isolates model choice at the same nominal effort.
- **Luna High versus Luna Low** measures the observed effect of raising Luna’s effort.
- **Terra Medium versus Terra Low** measures the observed effect of raising Terra’s effort.
- **Luna High versus Terra Low** compares report quality, reasoning tokens and price-weighted usage for each role.
- **Winner versus closest alternative** shows the practical trade-off behind the recommendation. Use both matched tasks when comparing finalists.

Report task-specific ratios alongside absolute counts. Explain whether extra usage came from reasoning, visible output or additional input where the trace supports that interpretation. Avoid inferring a universal effort multiplier from one task.

Calculate an illustrative Standard-speed credit equivalent for each run using the published rates for its exact model and the observed mix of uncached input, cached input and output. Record the rate date and show the calculation. Keep raw token measurements visible alongside this price-weighted comparison. No subscription usage estimate is needed. [Codex pricing](https://learn.chatgpt.com/docs/pricing)

## Practitioner research

Search the six calendar months preceding execution and record the exact cutoff. Include first-hand Codex reports concerning **Luna and Terra** in generations 5.5, 5.6 or 6.x. Prefer practitioners or maintainers who disclose the task, model, effort and observed outcome. Give side-by-side comparisons and inspectable traces greater weight than general preferences.

For each useful source, record its date, link, generation, workload, finding and limitation. Distinguish practitioner experience from official documentation and vendor examples. Use earlier-generation findings as context. State where credible evidence is sparse, and keep outside token figures out of the CheckMade results.

## Report and acceptance

Save the comprehensive report as:

`EngineeringHandbook/agent_guidance/canonical_shared_agents/YYYY-MM-DD_runner_model_effort_benchmark.md`

Use the local completion date in the filename and leave the report unstaged.

Open with a **one-page executive summary** that stands on its own. Explain which tasks exposed meaningful differences in judgement, the measured token volumes, what higher effort bought, and the most consequential observed miss. State what the 18-run design leaves uncertain.

**End the executive summary with a three-row recommendation table**, one row per runner. Give the recommended model and effort, closest alternative, decisive quality or rework difference, measured usage trade-off between those candidates, and confidence. If the evidence is insufficient for a dependable default, say so in that row.

The report body should include the frozen prompts, fixtures, environment, run order, answer keys, scores, token counters, paired comparisons, practitioner sources and limitations. Include enough response excerpts to audit material findings after the worktree is removed. Keep raw session logs, TRX and SARIF local.

Before handoff, reconcile all 18 scored runs or identify blocked cells, recompute the tables from the trial ledger, verify that each recommendation follows the same decision rule, and check the report at its requested EngineeringHandbook path.