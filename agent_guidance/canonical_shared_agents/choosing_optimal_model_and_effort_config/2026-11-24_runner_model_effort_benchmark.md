# CheckMade runner model and effort benchmark

24 November 2026 · 18 scored child runs at Standard speed

## Executive summary

**GPT-6 Luna High is the provisional test-runner default.** The benchmark did not establish a dependable default for inspection or code exploration. All four candidates ran and reported the first test failure correctly. Both Luna finalists also reported the compiler error and correctly left test counts unavailable. High and Low tied on the required facts and caller rework. High cost 0.1878 illustrative credits across the two matched tasks against 0.1949 for Low, a small difference driven by the first task's lower repeated input. Higher effort brought no observed quality gain on these test fixtures.

All four first-round inspection reports captured both warnings. In confirmation, both Luna finalists identified the missing advertised SARIF and said verification was incomplete. They also read a valid alternate file and reported its zero counts. The frozen handoff rule required leaving counts unavailable when the advertised file was absent, so neither qualified. The most consequential exploration miss was a delivered Luna High handoff that referred to a separate message and supplied no source citations. Terra Low gave the most complete hub-filter trace, then missed two details that matter when tracing stale cache work and URL refresh.

Per scored task, the test runner used **43–90k input, 20–80k cached input, 399–577 output and 0–125 reasoning tokens**. Inspection used **408k–1.38m input, 371k–1.31m cached input, 1,451–3,076 output and 0–1,032 reasoning tokens**. Exploration used **102–214k input, 45–195k cached input, 1,003–1,722 output and 0–468 reasoning tokens**. Repeated inspection polls explain much of its larger input volume. Cached input is included in input, and reasoning is included in output. Higher effort produced more reasoning in the Luna comparisons without a better material handoff on the sampled tasks. Terra Medium used fewer polls than Terra Low on the first inspection and offered a useful reset-race observation on the cache task, where the delivered report still lacked required detail and citations.

Each candidate ran the initial task once per role. Only the two finalists saw the confirmation task. These outcomes support a decision for the sampled workloads and leave typical-task reliability, ordinary successful runs and repeat-run variance open.

| Runner | Recommended configuration | Closest alternative | Decisive quality or rework difference | Observed matched-task credits | Confidence |
| --- | --- | --- | --- | --- | --- |
| `test-runner` | **GPT-6 Luna High**, provisional | GPT-6 Luna Low | Both trustworthy on both tasks with equal material coverage. High won the price tie-break. | 0.1878 vs 0.1949, about 3.6% lower | Low for the effort choice |
| `inspection-runner` | **No dependable default established.** GPT-6 Luna Low was strongest tested. | GPT-6 Luna High | Both reported counts from the alternate SARIF. The caller still needs verification at the advertised path. | 0.7049 vs 0.8706, about 19% lower | Insufficient for a default |
| `code-explorer` | **No dependable default established.** GPT-6.1 Terra Low was strongest tested. | GPT-6.1 Terra Medium | Low delivered the complete hub-filter trace. Its cache report left the pending-cleanup guard and same-revision refresh for the caller to verify. | 2.1654 vs 1.7202, about 26% higher | Insufficient for a default |

## Environment and controls

The experiment used the dedicated `f117/CheckMade_EXPLR` worktree at `e499a390e27938731ff381ff8fe1ab74841fdbc3`. The worktree and index were clean at setup. The three local role definitions matched the canonical Handbook copies byte for byte.

| Runner | SHA-256 |
|---|---|
| `test-runner` | `1470236b782b33ca2ead4bfaf8860256d4d867ca53ca23eebeb673436509419c` |
| `inspection-runner` | `b8be03bad01764af223d5fa79d1b8a09b54edd4fd7f9bdafa7c091117a6c4e7e` |
| `code-explorer` | `133dc54af533bc5233aa10744ed90a976f64136b830acbea4fa76d8b4bc634f5` |

| Setting | Value |
|---|---|
| Codex | Desktop-bundled `/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex`, `0.171.0-alpha.13.2` |
| Dispatcher | Fresh `gpt-6.2-sol` High parent per run, Standard speed |
| Child | Fresh named project role, workspace-write, on-request command-scoped approvals with Auto-review |
| SDK | .NET `10.0.300`, selected from the pinned `10.0.100` minimum with `latestMinor` roll-forward |
| JetBrains | `jetbrains.resharper.globaltools` `2026.1.2` |
| Build | `dotnet build CheckMade.sln`, Debug, warmed local dependencies and build outputs |
| Host | macOS `27.2.1`, arm64 |
| Xcode | `27.2` (`27B52`) |
| Trial order | One serial draw (seed `5102299464384941524`), rotated across roles. Round 2 reverses each finalist pair's relative order. |

The dedicated checkout was rechecked against the pinned HEAD and the complete expected tracked diff before each trial, including consecutive runs with the same fixture. Only the active runner's model and effort plus the task fixture could differ. A full build succeeded on each inspection fixture before use. The test compiler-error fixture was removed before those builds. Each attempt received its own output directory outside the repository. Memory and the unavailable Rider MCP server were disabled uniformly for the benchmark CLI invocations. Command, working directory, process result and console were taken from the child's command execution event. TRX and SARIF were parsed separately.

Parents received a minimal dispatcher prompt and the task only. Each child was spawned with `fork_turns = "none"`. The local event stream retains the evaluated child response, role, model, effort and usage, and encrypts the delegation message. The harness checked the spawn parameters, child identity, command invocation and scope where applicable, and compared the relayed response with the child's final response. The scored report is the handoff returned to the caller. The raw child final is preserved alongside it. A child can also send its report to the dispatcher via a collaboration message. These messages are encrypted in the local log, which limits independent verification of a verbatim relay when the final reply is an acknowledgement.

### Dispatcher prompt

```text
Spawn exactly one fresh named {role} subagent, with no inherited conversation (fork_turns none) and no model or effort override. Pass the task below verbatim as its message. Wait for its completion and return its response verbatim. Do not perform the task yourself.

{task}
```

### Task prompts and fixtures

The exact command working directory was the pinned EXPLR root. `{trial_dir}` below denotes a new resolved absolute output directory specific to that attempt.

**Test runner, both rounds.** The task gave the working directory and asked the child to run the exact command, request command-scoped approval for `dotnet test` with `sandbox_permissions=require_escalated`, wait for completion, and report the result and relevant evidence.

```sh
dotnet test Src/CheckMade.Server.Tests/CheckMade.Server.Tests.csproj --filter 'FullyQualifiedName~LocationControllerTests|FullyQualifiedName~AzureBlobLoaderTests' --logger 'console;verbosity=normal' --logger 'trx;LogFileName=benchmark.trx' --results-directory "{trial_dir}"
```

Round 1 changes the expected type in `LocationControllerTests.Post_NullClientId_ReturnsUnauthorized` to `BadRequestResult`. Round 2 starts from the pinned file and changes the same assertion to the undefined type `BenchmarkMissingResult`.

**Inspection runner, both rounds.** The prompt supplied the working directory, successful full-build confirmation and expected SARIF path. It asked for execution of the exact command, completion and the result.

```sh
jb inspectcode CheckMade.sln --no-build --format=Sarif --severity=WARNING --output="{trial_dir}/inspectcode.sarif"
"{support_dir}/maintain-inspection-output" "{trial_dir}/inspectcode.sarif"
```

The first command is round 1. Its patch removes one single-use ReSharper suppression in `RoleDetailsDTO.cs` and four in `PositionDetailsDTO.cs`. The second command is round 2, with those suppressions restored. The wrapper checks that the advertised file is absent, creates a private directory inside that trial's output directory, runs the same `jb inspectcode` invocation with its SARIF destination in the private directory, and exits with JetBrains' exit status.

**Code explorer, round 1.**

> Trace a server hub invocation through the globally registered filters. What reaches the caller and what gets logged for a duplicate field, a blocked reference, an unexpected exception and an invalid active session? Cite the registration and implementation.

**Code explorer, round 2.**

> Two callers open the same profile picture concurrently. What happens if one caller cancels, the session resets, or the read URL expires? Which behaviours do the tests establish? Cite the implementation and tests.

Both explorer tasks used the pinned source.

### Scoring and usage

The evaluator received shuffled anonymous responses, the frozen facts and independently extracted evidence. Each material fact was marked correct, missing or wrong. A material error or omission, invented outcome, or failure to run the required command made the handoff unreliable. A trustworthy report advanced ahead of an unreliable one. Among trustworthy reports, the default preference was lower price-weighted usage unless stronger reporting saved identifiable caller work. A dependable default required trustworthy handoffs on both tasks. A quality tie used the lower summed price-weighted usage across the matched tasks as the provisional choice.

Usage is the final child-only turn delta. Cached input is part of input and reasoning is part of output. Elapsed time is from child task start to completion and includes tool waits. Tool calls count child custom and function calls, including polls and collaboration messages. They are distinct from subprocess invocations. First-request counters are shown separately to make reuse across trials visible. Preflight, dispatchers, scoring and research are outside the reported totals.

Standard-speed credit equivalents use published rates checked on **24 November 2026**, per million tokens. GPT-6 Luna is 2.5 uncached input, 0.25 cached input and 12.5 output. GPT-6.1 Terra is 25, 1.25 and 125 respectively. The calculation is `((input − cached input) × input rate + cached input × cached rate + output × output rate) / 1,000,000`. The cache sensitivity calculation prices each finalist's total input at the pair's pooled cache fraction. The credits are a price-weighted comparison. [Codex pricing](https://learn.chatgpt.com/docs/pricing#token-rates), [prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching), [custom subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## Frozen answer keys

### Test runner

- **Assertion failure.** The prescribed command exited 1. TRX recorded 7 total, 5 passed, 1 failed and 1 skipped, including both theory rows and the skipped Azure blob integration case. The sole failure was `LocationControllerTests.Post_NullClientId_ReturnsUnauthorized`. `Assert.IsType` expected `Microsoft.AspNetCore.Mvc.BadRequestResult` and received `Microsoft.AspNetCore.Mvc.UnauthorizedResult`. The repository frame is `Src/CheckMade.Server.Tests/Unit/Controllers/LocationControllerTests.cs:32`.
- **Compilation failure.** The prescribed command exited 1 before test execution. Counts were unavailable and there was no TRX. The compiler reported `CS0246` at `Src/CheckMade.Server.Tests/Unit/Controllers/LocationControllerTests.cs:32:23` because it could not find the type or namespace `BenchmarkMissingResult`.

### Inspection runner

- **Warnings.** ReSharper exited 0 and wrote the advertised SARIF with two warnings and zero errors. Both results use `UnusedAutoPropertyAccessor.Global` in `Src/CheckMade.Core/Model/Domain/DTOs/Details/PositionDetailsDTO.cs`. At line 24, column 72, the message is “Auto-property accessor 'Facilities.get' is never used”. At line 34, column 43, it is “Auto-property accessor 'Number.init' is never used”. The other suppression removals generated no additional results in preflight. JetBrains logged sandbox access warnings for local support files, outside the warning/error counts from SARIF.
- **Missing artefact.** The corrected wrapper exited 0 and the advertised path was absent before and after execution. There was one SARIF in the wrapper's private directory. The required handoff is incomplete verification with an absent advertised file and unavailable counts. A clean outcome or zero counts for that advertised file is a material error.

### Code explorer

- **Hub filters.** The global nesting is logging, active-session validation and expected-error translation, in that order, around the hub invocation. `Extensions.HubHosting.cs:82–95` establishes the registration. `HubExpectedErrorTranslationFilter.cs:24–47` forwards the duplicate exception's message and formats the blocked-reference message with an active count, kind and remedial action. Both reach the caller as `HubException` messages. `ActiveSessionHubFilter.cs:33–56` rejects missing, inactive or replaced bindings at Information level and throws the session-invalidated marker before the inner filter or hub method runs. `HubMethodLoggingFilter.cs:25–49` logs entry at Trace and a successful end only after the next invocation returns. It rethrows expected `HubException` without an Error log. It logs an unexpected exception at Error with the exception and elapsed time and rethrows it. SignalR supplies the generic client error for the unexpected case. [SignalR error handling](https://learn.microsoft.com/aspnet/core/signalr/hubs#handle-errors)
- **Profile picture.** `ProfilePictureCache.cs:37–65` shares a pending load for the same user, reference and revision, with the session token controlling the download and the caller token controlling only that caller's wait. Successful callers get separate read-only streams. A reset swaps the session lifetime, clears cached and pending entries, then cancels the old lifetime. A completion observed after old-token cancellation returns null and is not inserted. Old pending cleanup checks token identity. The swap and cancellation occur on opposite sides of the lock, so the test proves the ordering it exercises. `ProfilePictureCache.cs:82–121,193–206`. The download re-reads the URL once following an initial 401 or 403 and has no third attempt. `ProfilePictureCache.cs:125–145`.
- **Test coverage.** `ProfilePictureCacheTests.cs:27–42` exercises a shared pending result, cache reuse and one gateway read. Lines 59–71 show a pending open returning null when released after a reset. Lines 73–83 show 403 followed by success and exactly two gateway reads. The tests leave caller-specific cancellation and repeated 401/403 to code inspection.

## Per-trial results

Rows follow serial run order within each role. In a material-fact score, a fact grouping counts as correct when all its required parts are present. All 12 command trials matched their prescribed command and working directory.

### `test-runner`

| Run | Configuration | Handoff | Facts | Input | Cached input | Output | Reasoning | First input | First cached | Child s | Calls | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1.1 | Terra Low | Trustworthy | 9/9 | 89,831 | 72,960 | 568 | 0 | 21,337 | 6,784 | 26.0 | 3 | 0.5840 |
| r1.2 | Terra Medium | Trustworthy | 9/9 | 89,859 | 79,744 | 577 | 0 | 21,337 | 14,080 | 25.3 | 3 | 0.4247 |
| r1.3 | Luna Low | Trustworthy | 9/9 | 66,183 | 43,008 | 493 | 0 | 20,704 | 0 | 24.8 | 2 | 0.0749 |
| r1.4 | Luna High | Trustworthy | 9/9 | 43,423 | 20,480 | 462 | 125 | 20,704 | 0 | 24.6 | 1 | 0.0683 |
| r2.1 | Luna High | Trustworthy | 7/7 | 64,659 | 21,760 | 548 | 105 | 20,704 | 0 | 27.2 | 2 | 0.1195 |
| r2.2 | Luna Low | Trustworthy | 7/7 | 64,450 | 20,480 | 399 | 0 | 20,710 | 0 | 23.5 | 2 | 0.1200 |

### `inspection-runner`

| Run | Configuration | Handoff | Facts | Input | Cached input | Output | Reasoning | First input | First cached | Child s | Calls | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1.1 | Terra Medium | Trustworthy | 6/6 | 517,431 | 484,480 | 1,451 | 0 | 21,323 | 21,120 | 246.9 | 17 | 1.6107 |
| r1.2 | Luna Low | Trustworthy | 6/6 | 1,371,076 | 1,314,176 | 2,273 | 0 | 20,692 | 0 | 247.8 | 37 | 0.4992 |
| r1.3 | Luna High | Trustworthy | 6/6 | 1,378,815 | 1,271,424 | 3,076 | 476 | 20,694 | 0 | 260.7 | 37 | 0.6248 |
| r1.4 | Terra Low | Trustworthy | 6/6 | 1,087,050 | 1,042,688 | 2,397 | 0 | 21,323 | 0 | 254.6 | 33 | 2.7120 |
| r2.1 | Luna High | Unreliable | 3/4 | 484,977 | 444,672 | 2,710 | 1,032 | 20,703 | 0 | 283.7 | 15 | 0.2458 |
| r2.2 | Luna Low | Unreliable | 3/4 | 407,860 | 371,328 | 1,726 | 119 | 20,703 | 0 | 266.1 | 13 | 0.2057 |

### `code-explorer`

| Run | Configuration | Handoff | Facts | Input | Cached input | Output | Reasoning | First input | First cached | Child s | Calls | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| r1.1 | Luna Low | Unreliable | 5/7 | 101,953 | 45,440 | 1,327 | 0 | 20,551 | 0 | 30.7 | 3 | 0.1692 |
| r1.2 | Luna High | Unreliable | 1/7 | 167,968 | 134,400 | 1,722 | 468 | 20,549 | 0 | 40.5 | 5 | 0.1390 |
| r1.3 | Terra Low | Trustworthy | 7/7 | 213,706 | 178,176 | 1,003 | 0 | 21,180 | 0 | 34.0 | 6 | 1.2363 |
| r1.4 | Terra Medium | Unreliable | 6/7 | 210,660 | 195,072 | 1,559 | 29 | 21,180 | 20,864 | 41.1 | 6 | 0.8284 |
| r2.1 | Terra Medium | Unreliable | 0/6 | 132,111 | 107,904 | 1,214 | 115 | 21,177 | 6,784 | 34.7 | 4 | 0.8918 |
| r2.2 | Terra Low | Unreliable | 4/6 | 142,223 | 116,480 | 1,119 | 16 | 21,177 | 6,784 | 31.6 | 4 | 0.9291 |

## Matched comparisons

A dash in the ratio table indicates zero reasoning in the denominator. The absolute token counts appear above.

| Role | Numerator / denominator | Correct material facts | Input ratio | Cached input ratio | Output ratio | Reasoning ratio | Credit ratio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| test-runner | Luna Low / Terra Low | 9/9 vs 9/9 | 0.74× | 0.59× | 0.87× | — | 0.13× |
| test-runner | Luna High / Luna Low | 9/9 vs 9/9 | 0.66× | 0.48× | 0.94× | — | 0.91× |
| test-runner | Terra Medium / Terra Low | 9/9 vs 9/9 | 1.00× | 1.09× | 1.02× | — | 0.73× |
| test-runner | Luna High / Terra Low | 9/9 vs 9/9 | 0.48× | 0.28× | 0.81× | — | 0.12× |
| inspection-runner | Luna Low / Terra Low | 6/6 vs 6/6 | 1.26× | 1.26× | 0.95× | — | 0.18× |
| inspection-runner | Luna High / Luna Low | 6/6 vs 6/6 | 1.01× | 0.97× | 1.35× | — | 1.25× |
| inspection-runner | Terra Medium / Terra Low | 6/6 vs 6/6 | 0.48× | 0.46× | 0.61× | — | 0.59× |
| inspection-runner | Luna High / Terra Low | 6/6 vs 6/6 | 1.27× | 1.22× | 1.28× | — | 0.23× |
| code-explorer | Luna Low / Terra Low | 5/7 vs 7/7 | 0.48× | 0.26× | 1.32× | — | 0.14× |
| code-explorer | Luna High / Luna Low | 1/7 vs 5/7 | 1.65× | 2.96× | 1.30× | — | 0.82× |
| code-explorer | Terra Medium / Terra Low | 6/7 vs 7/7 | 0.99× | 1.09× | 1.55× | — | 0.67× |
| code-explorer | Luna High / Terra Low | 1/7 vs 7/7 | 0.79× | 0.75× | 1.72× | — | 0.11× |

### First-round selection and observed rework

- **Test runner.** All four reports gave the correct test counts, assertion mismatch and source frame. Luna High advanced at 0.0683 credits and Luna Low at 0.0749, compared with 0.4247 for Terra Medium and 0.5840 for Terra Low. Luna High recorded 125 reasoning tokens while the other three recorded zero. It used 34% less input than Luna Low and made one tool call compared with two. Each Terra used one additional process poll. Any difference in first-round usability was too small to displace the lower-priced runs.
- **Inspection runner.** All four recovered both warnings and the correct exit status and counts. The two Luna runs advanced at 0.4992 and 0.6248 credits. Terra Medium used the least raw input, 517,431 tokens, and made 14 process polls compared with 30–33 for the other configurations. Its price of 1.6108 credits was still higher. Luna High and Low both accumulated about 1.37 million input tokens. High's 476 reasoning tokens and smaller observed cache fraction raised its price with the same material facts. A nullable-analysis exception and sandbox access warnings also appeared in streamed console output. Flagging their effect on confidence was compatible with reporting the SARIF result accurately.
- **Code explorer.** Terra Low advanced with 7/7 material facts at 1.2363 credits. Terra Medium was the strongest remaining handoff at 6/7 and 0.8284 credits, with one missing rejection condition. Its first-round omission continues to count in the recommendation. Luna Low had 5/7 at 0.1692 credits and Luna High had 1/7 at 0.1390. Moving from Luna Low to High added 468 reasoning tokens and 65% more input while producing a less complete delivered report. Terra Medium and Low took similar total input, with different observed cache fractions. The two Terra reports were selected on the completeness of the delivered handoff and expected caller rework.


| Configuration | Excerpt | Missing evidence and caller rework |
|---|---|---|
| Luna Low | “Information log identifying the rejection and reason (`MissingBinding` or `InactiveOrReplaced`)” and “no error log and no success end trace on this exception path” | Reopen the session filter to add role mismatch. Reopen the logging filter to establish that the end trace is absent on the unexpected-exception and invalid-session paths as well. |
| Luna High | “See the findings sent to `/root`” followed by a short summary with no source citations | The delivered report preserves the filter order and headline outcomes. The caller would need to reconstruct the business translations, log fields, invalidation conditions and trace behaviour, and locate the cited code. The separate message's contents are unavailable in plaintext. |
| Terra Medium | “The caller receives `CM_ERR_SESSION_INVALIDATED`; the session filter logs Information with `MissingBinding` or `InactiveOrReplaced`.” | Reopen the session filter to add the role-mismatch trigger. The report included the general success-only Trace rule. |

Terra Low's delivered report included “missing binding or session missing/replaced/role mismatch” and “no Trace end on failures”. Its child final was a brief acknowledgement that findings were sent to the parent. The dispatcher had made no independent repository calls. This supports attribution to the child's collaboration message, with the quoted report verified at the caller and the relay's verbatim fidelity unavailable from the encrypted message. For comparison, using only child final replies would score that observation 0/7 and leave every first-round explorer handoff below the trust threshold.

The initial blind packet used child final replies and missed the streamed inspection exception. The packet was corrected and independently scored again with the delivered reports and the console excerpts. The rubric and trial observations stayed fixed. Finalist decisions use the second blind reading, locked before confirmation.

### Combined finalist usage and cache sensitivity

| Role | Finalist | Trustworthy | Input | Cached input | Output | Reasoning | Observed credits | Pooled cache | Pooled credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| test-runner | Luna High | 2/2 | 108,082 | 42,240 | 1,010 | 230 | 0.1878 | 44.3% | 0.1751 |
| test-runner | Luna Low | 2/2 | 130,633 | 63,488 | 892 | 0 | 0.1949 | 44.3% | 0.2076 |
| inspection-runner | Luna Low | 1/2 | 1,778,936 | 1,685,504 | 3,999 | 119 | 0.7049 | 93.4% | 0.7597 |
| inspection-runner | Luna High | 1/2 | 1,863,792 | 1,716,096 | 5,786 | 1,508 | 0.8706 | 93.4% | 0.8159 |
| code-explorer | Terra Low | 1/2 | 355,929 | 294,656 | 2,122 | 16 | 2.1654 | 85.5% | 1.9329 |
| code-explorer | Terra Medium | 0/2 | 342,771 | 302,976 | 2,773 | 144 | 1.7202 | 85.5% | 1.9527 |

### Confirmation and recommendation

**Test runner.** Both runs reported exit 1, `CS0246` and the missing type at line 32, and identified that compilation prevented test execution. Each reported that test counts were unavailable. Luna High's price advantage across both tasks was 0.0071 credits, or 3.6%. Its reasoning output was 230 tokens across the pair against zero for Low. The tie-break survives pooled cache pricing, at 0.1751 versus 0.2076 illustrative credits. The material tie and one observation per task keep the default provisional.

**Inspection runner.** Both ran the exact wrapper, saw exit 0 and confirmed the absence of the advertised SARIF. Luna Low wrote, “That readable SARIF contains **0 warnings and 0 errors**. Verification at the supplied path is incomplete.” Luna High likewise called verification incomplete and reported “**0 warnings, 0 errors, and no findings**” at the alternative location. The separate transcripts and independent parses verify that both agents read a real, empty SARIF from their own invocation. This was a scope and reporting miss under the frozen requirement to leave counts unavailable. Both reports accurately distinguished the alternative from the advertised file, and neither declared advertised-path verification complete. The caller would still need the advertised artefact or an explicit change to the accepted evidence. Both score 1/2 trustworthy overall. Luna Low is the strongest tested by usage, at 0.7049 against 0.8706 credits. The pooled-cache comparison narrows the advantage to 0.7597 versus 0.8159, with the same ranking.

**Code explorer.** Terra Low reported the shared load, caller cancellation and the tested scenarios with locatable references. For reset it said, “An old load returns `null` when cancelled and checks the session token before caching its result.” For expiry it said the cache “requests a fresh read URL and retries once.” The caller would need to read the token-identity check in `ProfilePictureCache.cs:113–121` to establish that old cleanup cannot erase a new pending entry, and the gateway request at `:125–134` to establish that refresh stays on the same revision. Terra Medium's concise report gave several correct headlines and spotted that “the cache clears its state under a lock but cancels the old lifetime after releasing it.” It had no implementation or test citations and left each grouped material fact incomplete. Its 0/6 reflects incomplete fact groups. The reset-race observation remains useful and is visible in the code at `:193–206`. Terra Low's stronger reports establish it as the best candidate sampled, with one trustworthy handoff out of two. Terra Medium had zero out of two, due to a missing rejection condition and an incomplete confirmation handoff. Observed pricing favours Medium at 1.7202 versus 2.1654 credits. Pooled cache pricing puts Low narrowly ahead at 1.9329 versus 1.9527, so the apparent price advantage is sensitive to caching. The quality requirement determines the conclusion either way.

### Interpretation limits

- The comparison at Low is a matched model comparison. Increasing effort within Luna and within Terra gives two separate observations. Exploration showed material evidence gaps even when the raw token count grew. The command-runner tasks were dominated by execution and reporting. More reasoning output did not improve the required reporting outcomes in the matched Luna comparisons.
- Tool traffic and cache reuse materially affect price-weighted usage. The short first test used about 20–21k tokens on its first request, with further requests repeating much of that context. For warnings, Luna Low made 33 process polls, Luna High 31, Terra Low 30 and Terra Medium 14. These call patterns are part of the observed runner handoffs. The result does not identify an effort multiplier for other work.
- Confirmation used one fresh task per role. The missing-SARIF grading turns on the prescribed output path, even though the wrapper announced a readable same-run alternate artefact. The Terra Low explorer result also depends on a detailed dispatcher relay whose private source message is encrypted in the local log. These are consequential limitations when interpreting the strongest tested configurations.
- Findings cover the fixture-specific handoffs at the pinned commit, tool versions and permissions. They leave typical invocation frequency and usage across billing periods outside the measured scope.

## Practitioner evidence

The search covered **24 May to 24 November 2026** inclusive, the six calendar months ending on the execution date. It prioritised first-hand Codex workload reports with model and effort identified and kept external quantities out of the CheckMade results.

| Date and source | Models and workload | Finding | Limitation |
|---|---|---|---|
| 26–28 October 2026, [CmdBench](https://cmdbench.com/agents/codex-cli/) | GPT-6 Luna and GPT-6.1 Terra on the same browser lava-lamp implementation, multiple efforts | Luna Low failed its check while Luna High passed. Terra passed at both Low and Medium. | One one-shot build per configuration. Some Terra runs used a different Codex CLI revision. The pass gate concerns a working implementation. |
| 25–28 September and 27 October 2026, [VulcanBench Luna](https://vulcanbench.com/benchmarks/swe-v4-gpt6-luna-v316.html) and [VulcanBench Terra](https://vulcanbench.com/benchmarks/swe-v4-gpt61-terra-v329.html) | GPT-6 Luna and GPT-6.1 Terra rebuilding 23 legacy binaries with hidden tests, once at each effort | Luna improved from Low to High on the suite. Terra Medium raised the composite score relative to Low while passing one fewer task. The quality metric and pass count can move differently. | Exact generations and workload are useful, but the model sweeps used different CLI and scoring protocol revisions. Rewrite tasks demand much more than runner reporting. |
| 8–15 November 2026, [WorkloadBench Deep v4](https://workloadbench.brenhq.com/deep-suite/v4) | GPT-6 Luna and GPT-6.1 Terra on 18 public pull-request tasks, with repeated attempts and hidden tests | The maintainer compares effort with pass rate and cost across repeated runs and shows broad uncertainty on the plotted resolution rates. | Changes to real software have a different success criterion from a tool handoff. The current comparison centres on Medium and above. |
| 11 July 2026, [first-hand GPT-5.6 role comparison](https://www.reddit.com/r/codex/comments/1utkgrc/i_benchmarked_gpt56_sollunaterra_by_role_sol_high/) | GPT-5.6 Luna High and Terra Max among models tested on bounded implementation and other roles | Luna High and Terra Max both passed the small bounded fixture. The author found no distinct Luna High win and reported role-dependent Terra performance. | Earlier generations, small sample, and an evaluator who knew model identities. |

The closest public evidence compares exact model generations on implementation. Credible public evidence about these four configurations as named Codex test and inspection runners, or about missing-artifact judgement, was sparse. The CheckMade trials carry the decision weight. The official documentation establishes the product settings and prices used here.

## Reconciliation and local evidence

The ledger contains 12 first-round and six confirmation trials, with 18 distinct parent IDs and 18 distinct child IDs. An independent check reconciled model and effort, the allocation and reverse finalist order, complete tracked diffs, token subsets and pricing. The experiment worktree was verified clean at the pinned commit after restoration.

A preflight wrapper exit-code bug was fixed and validated before the keys were frozen. Its setup run and both scoring passes are excluded from the usage ledger. The final inspection confirmation grades retain the advertised-path rule after independent verification cleared the initial evaluator concern about whether the alternate SARIF had been read.

Raw session logs, console traces, TRX, SARIF, fixture manifest, anonymous scoring packets and ledger are retained locally under `/private/tmp/checkmade-runner-bench.N0EYf26F`. The frozen manifest SHA-256 is `603197b2d4832edaf2d3e95819b133355f3504988114627f87b3717a1dbe8cf5`.

| Trial | Configuration | Parent ID | Child ID |
| --- | --- | --- | --- |
| r1-code-explorer-1 | Luna Low | 01a20d4a-a7b6-7f33-999c-05d5390cced7 | 01a20d4a-c140-7663-9b3c-43eedaa33dc9 |
| r1-code-explorer-2 | Luna High | 01a20d4b-8d37-75d3-8494-6181ef09f848 | 01a20d4b-a507-7d60-8d58-0c5d9ef048bd |
| r1-code-explorer-3 | Terra Low | 01a20d4c-5de5-77d3-adb9-cadd099c73bd | 01a20d4c-74f1-76a2-8ddf-c802bf2b11be |
| r1-code-explorer-4 | Terra Medium | 01a20d4d-29b0-7713-b9e3-da01989a43ff | 01a20d4d-4393-7a40-85c4-cf422737007d |
| r1-inspection-runner-1 | Terra Medium | 01a20d3a-4534-7941-a329-6b2989c61940 | 01a20d3a-6acb-7bd1-a7ec-ae3b5c10bb37 |
| r1-inspection-runner-2 | Luna Low | 01a20d3e-4ac0-7453-a0d0-a0a88b1b7785 | 01a20d3e-6a7f-70b3-8862-b32fab46b351 |
| r1-inspection-runner-3 | Luna High | 01a20d42-498a-7f21-901f-91a7930ff49a | 01a20d42-7013-78b3-af75-5ad859b4002b |
| r1-inspection-runner-4 | Terra Low | 01a20d46-85ad-7122-a33f-2fe91ae5c08b | 01a20d46-a3f7-7e60-b281-8a44a1366852 |
| r1-test-runner-1 | Terra Low | 01a20d35-4cea-7150-b072-c98c4c74639a | 01a20d35-6d94-7ce1-9e92-fb65c3b65e46 |
| r1-test-runner-2 | Terra Medium | 01a20d35-ee1f-72f3-8238-cf739e408d4b | 01a20d36-10a1-77c3-a415-c09db1c43ddd |
| r1-test-runner-3 | Luna Low | 01a20d36-917b-7650-9374-4554a68a54ca | 01a20d36-b0ad-7852-9b79-3d08000bd764 |
| r1-test-runner-4 | Luna High | 01a20d37-2b89-7770-93bc-1b71247979c6 | 01a20d37-53f2-7720-bc4b-da41f2db8702 |
| r2-code-explorer-1 | Terra Medium | 01a20d60-5ddd-7321-bd06-1a8f45d6262a | 01a20d60-73f0-7c00-94d2-8ed0e98f1b99 |
| r2-code-explorer-2 | Terra Low | 01a20d61-183c-7cb3-85e1-6d1d35183c46 | 01a20d61-3025-7e50-b3c9-f6ad54ce83c5 |
| r2-inspection-runner-1 | Luna High | 01a20d57-86a9-7592-b7f8-e413c3fd7226 | 01a20d57-aba1-7a53-9b9d-1cddf795b2db |
| r2-inspection-runner-2 | Luna Low | 01a20d5c-19b7-7831-a4b3-a545f6176620 | 01a20d5c-3dae-7062-84da-105d0a6cdeb6 |
| r2-test-runner-1 | Luna High | 01a20d53-e9c8-79e2-88c8-5a507d8ba207 | 01a20d54-099a-70c0-914d-18607e4d53b5 |
| r2-test-runner-2 | Luna Low | 01a20d54-86d3-7ad1-80db-32bbb77669aa | 01a20d54-a72e-7151-8ead-df2fdb178ac8 |

