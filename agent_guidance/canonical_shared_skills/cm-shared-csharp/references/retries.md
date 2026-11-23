# Retry policies

With Polly 8, set `RetryStrategyOptions.ShouldHandle` explicitly to select transient failures for the operation. The default handles all exceptions except `OperationCanceledException`. [Polly retry defaults](https://www.pollydocs.org/strategies/retry.html#defaults)

Use the HTTP status when an `HttpRequestException` carries one. For known exception wrappers, inspect and classify the underlying cause. When a retry replays an operation that failed with multiple exceptions, check that every cause is transient.
