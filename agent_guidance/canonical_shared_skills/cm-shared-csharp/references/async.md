# Async methods

- Use `ValueTask<T>` in hot paths or low-allocation code where the result is frequently synchronous.
- Avoid `async`/`await` when a synchronous fast path is common — return the completed task directly.
- Be explicit about completion and fault paths in async code.
- In context-independent library code, use `ConfigureAwait(false)` on each task you await because each await independently decides whether to capture the caller’s synchronization context. This avoids unnecessary queuing on a UI thread and lets that continuation proceed even if the UI thread is synchronously waiting for the operation.

Trace the synchronous path from a UI event to the first rendered feedback. An async method runs synchronously until an incomplete await. Use asynchronous I/O for reads and writes and move expensive CPU work off the UI thread. Marshal UI updates back to the dispatcher.

If cancellation interrupts a state change, await any cleanup needed to restore consistency with its own suitable time bound and a token that can still run it.
