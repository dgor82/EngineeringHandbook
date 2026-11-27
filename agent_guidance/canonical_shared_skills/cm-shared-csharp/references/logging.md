# Logging and diagnostics

- Use `Debug.WriteLine()` for temporary debugging and `ILogger.LogTrace()` for permanent low-level diagnostics. Do not use `LogDebug()`.
- Guard `LogTrace()` calls with `logger.IsEnabled(LogLevel.Trace)` when the log message involves non-trivial computation (the compiler hints at this; can be ignored for simple `O(1)` string interpolation).

Record significant decisions in domain terms. For example, for a filter, include the threshold, population size, representative exclusions and their reasons. Summarise the remainder. At an I/O boundary, record the purpose, a bounded summary of the request and result, and what happened next. Apply privacy limits to payloads as well as headers and attribute failures to the client or operation that observed them.
