# Async faults and timing

- **Simulating async faults**: Never use `Task.Yield()` to simulate an async fault — continuation timing is non-deterministic under CPU pressure, causing flaky tests. Use `TaskCompletionSource` and call `SetException` after the code under test has returned, guaranteeing the task was still pending when checked.
- Drive time and scheduling from the test. For example, advance a fake clock through waits or use a completion signal to coordinate tasks. Where real completion matters, wait for a positive condition with a generous upper bound and finish as soon as it holds.
- Subscribe before triggering an event that could be missed. To prove an effect was absent, observe through a known completion point. Record transient effects when checking only the final state could miss them.
