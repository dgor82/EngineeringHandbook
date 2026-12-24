---
name: cm-shared-csharp
description: >
  Apply shared C# conventions when writing or refactoring production or test code, and when changing related .NET configuration. Covers structural decisions, language idioms and runtime correctness.
---

# C# coding

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-csharp/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

Use domain objects to own business rules and state transitions. Prefer pure functions for calculations and transformations. Keep persistence and external effects at the architectural boundary. Construct stable implementation details directly and introduce an interface where callers need substitution or a boundary requires it.

Trace affected callers and preserve the input, equality, mutability and failure semantics they rely on. For dependency changes, check registrations against their consumers' lifetime requirements. Follow the repository's architectural boundaries, formatter settings and documented exceptions.

## Everyday conventions

- Always give booleans a prefix, such as `Is`, `Has` or `Can`. Name delegates with verbs and factory methods with `Create` or `Build`. Omit the `Async` suffix on async methods.
- Seal classes by default and document intended inheritance. Mark non-capturing lambdas `static`. Use braces on conditionals and loops, including single-line bodies.
- Prefer declarative LINQ expressions for sequence transformations, filtering, aggregation and queries where they express intent more clearly than imperative loops. Keep predicates and projections free of side effects. Prefer explicit loops for stateful processing and sequencing side effects.
- Use US English in code and UK English in user-facing copy.

## Refactoring as you implement

As you change code, look for existing behaviour you can reuse, duplication the change introduces or exposes, and logic that belongs on another type. Extract literally duplicated logic when it appears twice. When similar implementations differ, wait for three distinct implementations before introducing a common abstraction.

Do warranted refactoring within the scope of the task, weighing its size against the regression risk. Flag tangential refactoring that carries material risk as technical debt.

When extracting shared logic, reorganising a type or optimising a hot path, consult [Refactoring and type organisation](references/refactoring.md).

## Common changes

These use cases overlap, and each lists suggested starting points. As you work, use the [reference index by decision](#reference-index-by-decision) to find and apply any additional guidance relevant to your change.

- **Add a domain concept or business rule.** Start with [behaviour ownership](references/behaviour-ownership.md) and [domain types](references/domain-types.md). Check [errors](references/errors.md) when validation can fail and [equality](references/equality.md) when instances will be compared.
- **Integrate an external service.** Use [architecture](references/architecture.md) to place the adapter and [dependencies](references/dependencies.md) to wire it into callers. Check [async](references/async.md) for asynchronous calls, [errors](references/errors.md) for the failure contract and [retries](references/retries.md) when calls can be retried.
- **Change a database query or read model.** Check [persistence](references/persistence.md) for join shape or subtype storage, [LINQ](references/linq.md) for sequence operations and [collections](references/collections.md) for the result contract.
- **Fix stale or inconsistent shared state.** Trace [cache invalidation](references/cache-consistency.md), [dependency lifetimes](references/dependencies.md) and [async completion](references/async.md) where they affect which value reaches the caller. Use the [test code guidance](../cm-shared-test-code/SKILL.md) to reproduce the failure.
- **Change screen navigation or bound state.** Establish the [ViewModel lifetime](references/navigation-lifetimes.md) and [who owns the state](references/behaviour-ownership.md). For Avalonia bindings or reactive properties, follow the [Avalonia guidance](../cm-shared-axaml-coding/SKILL.md) where installed.
- **Fix a regression.** Start with the [test code guidance](../cm-shared-test-code/SKILL.md) to choose a boundary and an assertion that reproduces the bug. Follow the decision index for the mechanism the fix changes.

## Reference index by decision

Each C# reference appears once in this index. Open each matching reference as its decision arises. For a bug fix or when designing, writing or refactoring tests, also use the [test code guidance](../cm-shared-test-code/SKILL.md). For edits to Avalonia views, converters or UI-bound ViewModels, use the [Avalonia guidance](../cm-shared-axaml-coding/SKILL.md) where installed.

### Structure and ownership

- Adding a feature slice, choosing a paradigm, or changing layers, visibility or composition → [Architecture and domain boundaries](references/architecture.md).
- Placing domain logic, factories, coordinators or utility methods → [Behaviour ownership](references/behaviour-ownership.md).
- Extracting helpers, organising large types and extension methods, or optimising a hot path → [Refactoring and type organisation](references/refactoring.md).
- Choosing a domain type, modelling states or outcomes with discriminated unions or closed hierarchies, changing construction or validation, or updating enums and their switches → [Domain types and validation](references/domain-types.md).
- Implementing equality, comparing nullable operands or choosing collection key semantics → [Equality and comparers](references/equality.md).
- Adding a service, choosing a dependency or delegate, changing registrations, disposal or background work → [Dependency injection and lifetimes](references/dependencies.md).
- Passing navigation data or reusing a screen instance → [ViewModel lifetimes](references/navigation-lifetimes.md).

### Contracts and language choices

- Validating input, selecting a result or exception, or writing a guard or production assertion → [Errors and guard clauses](references/errors.md).
- Choosing, exposing, snapshotting, initialising or passing a collection → [Collection contracts](references/collections.md).
- Filtering, joining, or enumerating a sequence more than once → [LINQ queries](references/linq.md).
- Choosing optional members, a configurable argument, a named constant or a quantity with units → [Parameters, units and literals](references/parameters.md).
- Adding awaits, keeping the UI responsive, protecting cleanup on cancellation or choosing a synchronous fast path → [Async methods](references/async.md).

### Runtime behaviour and infrastructure

- Writing diagnostic output or adding structured trace logging → [Logging and diagnostics](references/logging.md).
- Formatting values for display, telemetry or another component to parse → [Culture and formatting](references/formatting.md).
- Representing or persisting an instant in .NET or PostgreSQL → [Timestamps](references/timestamps.md).
- Reading, refreshing, invalidating or writing through a shared cache → [Cache consistency](references/cache-consistency.md).
- Configuring retries or handling wrapped failures from an external service → [Retry policies](references/retries.md).
- Changing a stored format or wire protocol, joining independent one-to-many relationships, storing polymorphic data or persisting state transitions → [Persistence](references/persistence.md).

### Codebase conventions

- Adding comments, XML documentation or explanations of an external constraint → [Code comments](references/comments.md).
- Introducing shared interception, logging, validation or error-handling infrastructure → [Cross-cutting behaviour](references/cross-cutting.md).
- Changing shared build properties, line endings or Key Vault configuration → [Build and repository configuration](references/build-configuration.md).

Verify affected public behaviour and consequential failure or lifetime paths using focused tests and the relevant repository checks.
