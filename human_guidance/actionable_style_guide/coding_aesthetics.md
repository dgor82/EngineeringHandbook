
# Style-Guide: Coding Aesthetics

- Prefer verb instead of noun names for delegates (e.g. `MapToInput` vs. `InputMapper`). See [Execution in the Kingdom of Nouns](http://steve-yegge.blogspot.com/2006/03/execution-in-kingdom-of-nouns.html)
- Optional members:
  - For non-collection members (e.g. of type `string` or some `struct`): make it nullable (e.g. `string?`) and use `null` to explicitly represent no value. 
  - For collection members: do NOT make it nullable in most cases, instead use an empty collection to represent no value. An empty collection doesn't require explicit not-null checks, iterating through an empty one simply returns no result. 
- For very simple, one-method interface/class without dependencies, prefer use of a delegate (see Nutshell-12, p. 178)
- When initialising Dictionaries, use new, succinct syntax: `[3] = "three"` instead of `{ 3, "three" }` for each entry (Nutshell-12, p. 206)
- Avoid very simple factories that only pass runtime arguments but don't have complex creation logic (from DI PPP p. 105). Instead, use [method injection](tech_specific/dotnet_ecosystem/pitfalls_di.md#constructor-and-factory-pitfalls). See [#315](https://github.com/CheckMadeLtd/CheckMade/issues/315) (no public access) for examples that were fixed.
- Omit the `Async` suffix from method names in our repositories.
- Prefix boolean names with `Is`, `Has` or `Can`. Start factory method names with `Create` or `Build`. Use braces even for single-line loops and conditionals.
- Give fixed business rules named constants. Require caller-owned business choices explicitly. A library can offer an overridable conventional default. Label an otherwise opaque argument at the call site, for example `includeArchived: true`. Name constants for their purpose and place private constants at the end of the type.
- Make units explicit. Prefer a type such as `TimeSpan` and include the unit in the name when a primitive is required, for example `timeoutMillis`.
- Split large types by responsibility using partial files such as `User.Validation.cs`. Put extension methods in `Extensions.*.cs` files.
- LINQ
  - Prefer `.First()` to `.Last()` (more efficient) in LINQ queries where both can achieve the desired output. 
  - Make use of named delegates/predicates in LINQ queries for improved readability or reusability.
  - Start with method syntax. Use query syntax when `let`, joins, nested `from` clauses or multi-key ordering make the query easier to follow.
- Accept IEnumerable<T> for collection parameters (don't constrain callers). 
  - When the implementation requires multiple passes or random access, materialize once at the top of the method (ToArray() / ToList()). 
  - Reserve IReadOnlyList<T> / IReadOnlyCollection<T> for parameters only when indexing or .Count is semantically required by the contract (not just an implementation convenience).
