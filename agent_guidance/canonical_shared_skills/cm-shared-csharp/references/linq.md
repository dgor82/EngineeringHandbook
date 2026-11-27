# LINQ queries

- Prefer `.First()` over `.Last()` (more efficient for most enumerables)
- Use named delegates/predicates for complex filters to improve readability
- Avoid uncorrelated subqueries in LINQ to Objects — they execute per outer iteration; extract the subquery result first
- In LINQ to Objects, use `Join` for flat inner matches and `GroupJoin` for grouped matches. For left joins, use `LeftJoin` where available or `GroupJoin` with `DefaultIfEmpty`. A nested `SelectMany` join enumerates the inner sequence per outer element.
- **Query syntax vs fluent syntax:** Default to fluent (method) syntax. Switch to query syntax when it eliminates friction, for example by using `let` for intermediate variables that would otherwise require repeated subexpressions, `join`/`group join` (cleaner than fluent `.Join()`/`.GroupJoin()` with four lambda arguments), multiple `from` clauses (transparent identifiers that fluent `SelectMany` makes awkward), and complex `orderby` with multiple keys.
