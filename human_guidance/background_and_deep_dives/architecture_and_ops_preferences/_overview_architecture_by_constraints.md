
# Architecture by Constraints

For enterprise software projects of medium to high complexity, I recommend the architectural constraints below. Well-defined domain concepts and rules give users a system whose behaviour they can learn and rely on. The architectural choices below limit the technologies and interacting parts engineers have to understand at once, so they can predict what a change will affect and keep the system maintainable as it grows.

## Recommended constraints

We maintain a comprehensive, **automated test suite** because the correctness of software can only be mathematically proven in very limited cases, and at enormous cost. This constraint—that we must write tests—actually accelerates development, despite the extra efforts, by catching bugs before they compound. [Testing trade-offs](../engineering_concepts/testing_tradeoffs.md)

We use a **single language across all platforms** and backend: C# for our cloud-based backend and, with the AvaloniaUI framework, also for iOS, Android, Linux, Windows, and macOS clients. This constraint eliminates entire categories of problems that arise from polyglot architectures. We don't need to translate concepts between languages or maintain multiple mental models of how things work.

We wrap primitive values in **strongly typed value objects** to make invalid states harder to represent. For example, `Geo` takes a `Latitude` and a `Longitude`, each with its own range check. Try `new Geo(91, 0, null)` and the latitude check throws before a location can be created. The result: we catch most bugs at compile time rather than runtime, and we can refactor continuously without fear. [Validated value objects](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_csharp_and_bcl.md#creating-validated-value-objects)

We constrain ourselves to **declarative over imperative code** where possible, e.g. making heavy use of LINQ—a fully functional, fluent interface for collection processing with strong foundations in Category Theory. Declarative code is easier to reason about and harder to break.

We model our domain using **object-oriented aggregates with functional embellishments**—entities encapsulate state and behaviour (OO), while immutable records, monadic error handling (`Result<T>`), and pure functions handle data transformations (FP). This constraint—using the right paradigm for each concern—gives us the cognitive clarity of entities-with-behaviour at the domain level while maintaining the safety and composability of functional techniques where applicable. [The mixed paradigm approach](../../actionable_style_guide/functional_style.md#the-mixed-paradigm-approach)

Our server instances are **stateless**, with each request independently loading state from the database, executing domain logic, and persisting changes back—eliminating entire classes of distributed state synchronization problems. Singleton caches accelerate reads without sacrificing statelessness. Optimistic locking handles the rare concurrent update conflict. Business state lives in the operational database; audit trails live in separate append-only storage. This constraint—separating "what is" from "what happened"—keeps both concerns simple and lets us reason about them independently. [Durable state and caches](../engineering_concepts/concurrency.md#durable-state-and-caches)

Our **database schema is relatively flat** to avoid many SQL migrations (details are serialized), yet main entities and stable relationships remain relational, allowing for query flexibility (—> best of both worlds, and another constraint that liberates). [Relational columns and JSONB](persistence_design.md#relational-columns-and-jsonb)

We practice **true multi-tenancy**, relying on code for clean tenant separation rather than the massive overhead of separate databases per client. This constraint forces us to write better code while dramatically reducing operational complexity. [Full multi-tenancy](tenant_isolation.md)

We build a **modular monolith** rather than jumping prematurely into microservices. We can easily break out modules when needed for security, deployment, scalability, or team reasons in the future, but we avoid the distributed systems overhead until it's necessary. Our monolith is furthermore constrained by application of principles like the Inversion of Control, Dependency Inversion, Dependency Injection and loose coupling (all to a pragmatic extent), thus helping to keep the domain model totally clean and free of technical dependencies. [Dependency injection in the style guide](../../actionable_style_guide/coding_principles.md#dependency-injection)

We constrain ourselves to **popular and generic dependencies** (libraries, frameworks, database etc.) which are used by millions of developers. The avoidance of exotic or niche technologies is pure risk management: when something breaks, we can find help. When we need to hire, we can find talent.

We constrain ourselves to the **vertical slicing method** of development across mobile, desktop, and backend, delivering complete features rather than horizontal layers. This constraint keeps us focused on user value, user feedback and short iterations rather than technical abstractions. [Vertical slicing](../../actionable_style_guide/engineering_practices.md#vertical-slicing)

## Closing Remarks

The pattern across all these constraints is the same: by limiting our choices, we expand our capabilities. Each constraint is a deliberate guardrail against the complexity trap, and taken together, they form a coherent architectural philosophy.