# Errors and guard clauses

- For a recoverable business-rule failure, return an explicit success/failure value such as `Result<T>`. Use an existing result type when available. A small domain-specific result can carry the value or failure reason.
- Contract violation or truly exceptional condition → throw an exception, such as `ArgumentException` or `InvalidOperationException`, using a guard clause where appropriate
- User input validation with user-facing messages → `Result<T>` (expected business logic, not exceptional)
- Key insight: don't wrap exceptions in `Result<T>` — exceptions flow through .NET infrastructure;

- Guard clauses: direct if-statement guards preferred over helper abstractions.

**Exceptions for control flow:** Never catch exceptions to branch logic (e.g., try/catch around a constructor to test validity). Exceptions are for truly exceptional conditions, not expected outcomes.

Keep `Trace.Assert` and `Debug.Assert` out of production control flow. Use a guard with an exception for a broken contract. Reserve `Debug.Assert` for temporary diagnostics.
