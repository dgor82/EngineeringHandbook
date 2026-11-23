
# Style-Guide: Coding Principles

- [Style-Guide: Coding Principles](#style-guide-coding-principles)
  - [SOLID Principles](#solid-principles)
  - [Design by Contract](#design-by-contract)
    - [Assertions vs. Exceptions in Practice](#assertions-vs-exceptions-in-practice)
    - [Debugging and Low-Level Diagnostics in Production Code](#debugging-and-low-level-diagnostics-in-production-code)
      - [Performance consideration](#performance-consideration)
  - [Composition over Inheritance](#composition-over-inheritance)
    - [Problems with implementation-inheritance](#problems-with-implementation-inheritance)
    - [Solution](#solution)
  - [Explicitness over Conciseness](#explicitness-over-conciseness)
    - [Examples:](#examples)
    - [Counter Example:](#counter-example)
  - [Depth vs Shortness of Functions](#depth-vs-shortness-of-functions)
  - [Dependency Injection](#dependency-injection)
    - [DI Container Libraries](#di-container-libraries)
  - [Aspect-Oriented Programming (AOP)](#aspect-oriented-programming-aop)
  - [Optimisation/Pessimisation](#optimisationpessimisation)
    - [Avoid Optimisation](#avoid-optimisation)
    - [Avoid Pessimisation](#avoid-pessimisation)
  - [Cultural Sensitivity](#cultural-sensitivity)
    - [1) Developer-facing](#1-developer-facing)
      - [Exception \& Debug messages](#exception--debug-messages)
      - [Logging](#logging)
      - [UiStrings](#uistrings)
      - [Line Breaks](#line-breaks)
      - [US vs. UK English](#us-vs-uk-english)
    - [2) User-facing](#2-user-facing)
    - [Machine-readable text](#machine-readable-text)

## SOLID Principles

Use SOLID as a guide to system design and orchestration but don't regard them as absolutes. Weigh it alongside potentially conflicting principles such as locality of behaviour and [function depth](#depth-vs-shortness-of-functions).

In other words, SOLID merely is one among multiple tools for understanding and solving design smells. What actually constitutes a design smell and which tools to apply for its removal in the end depends entirely on judgement and context! 

- S = Single Responsibility Principle
- O = Open/Closed Principle
- L = Liskov Substitution Principle
- I = Interface Segregation Principle
- D = Dependency Inversion Principle

See [where behaviour belongs](../background_and_deep_dives/engineering_concepts/domain_modelling.md#where-behaviour-belongs) for examples of applying these principles across domain and infrastructure boundaries.

## Design by Contract

In principle we aim to adhere to [DbC](../background_and_deep_dives/engineering_concepts/dbc.md) (originally described by Bertrand Meyer and implemented in the Eiffel language). It ensures that software components interact based on clearly and formally defined agreements on expected inputs, outputs, invariants etc. It complements our [testing strategy](./testing.md#introduction) to achieve system robustness.

Our pragmatic application of DbC means focusing on asserting pre-conditions mainly on the outer edges of modules/components (and especially when interfacing 3rd party libraries). 

**Note that this 'crashing fast and hard' approach represents the exact opposite of the 'defensive programming' anti-pattern**.

### Assertions vs. Exceptions in Practice

Use **guard clauses with exceptions** for all production checks of preconditions and invariants (rather than `Trace.Assert()`).

Write the condition directly where practical. When callers need to branch on an expected outcome, give them an explicit result or validation API they can use before construction.

1. **Controlled Failure Paths**: Exceptions integrate with the application's error handling infrastructure (`try/catch`, `ILogger`, monitoring). `Trace.Assert()` can terminate processes unpredictably, especially in cloud environments like Azure Functions, potentially causing cascading failures (see [pitfalls](./tech_specific/dotnet_ecosystem/pitfalls_csharp_and_bcl.md#traceassert-in-production-code)).

2. **Unified Observability**: Diagnostics should flow through the application’s logging pipeline, such as `Serilog` sinks, with structured logging, correlation IDs, and contextual enrichment. Assertions create a parallel diagnostic stream via `TraceListener` that lacks these benefits and adds cognitive overhead.

3. **Tests Are for Correctness**: Beyond precondition checking, extensive assertions for code correctness belong in tests. Production code becomes less cluttered with 'just in case' assertions and can focus on runtime uncertainties (external systems, user input, environment).

This keeps systems resilient (no uncontrolled failures), observable (unified logging), and testable (assertions where they belong).

Note that this doesn't cover expected validation failures with user-facing error messages, which can be handled via [`Result<T>`/ROP](./functional_style.md#resultt-and-rop).

### Debugging and Low-Level Diagnostics in Production Code

1. Use `Debug.Assert()` or `WriteLine()`/`WriteIf()` for **temporary** debugging purposes.
2. For permanent low-level diagnostics, we use `ILogger`'s `LogTrace()`, useful for correlation/tracing data (requires logger config set to `Verbose`).
3. Assuming `Debug.WriteLine()` can be observed in Production e.g. via Azure's live console stream, this probably leaves no space or justification for any usage of `LogDebug()` via `ILogger` due to overlapping semantics. 

#### Performance consideration
`Debug` methods are compiled out from Release builds anyway, but usages of `LogTrace()` should use a guard (`logger.IsEnabled(LogLevel.Trace)`) guard in case the composition of the log message string involves non-trivial computations (the compiler always shows a hint but it can be ignored for log messages with `O(1)` string composition complexity). 

## Composition over Inheritance

In OOP design, we prefer composition over inheritance. 

### Problems with implementation-inheritance
1. OOP Languages are designed with the assumption that sub-typing (for polymorphic use) and implementation sharing (to avoid duplication) go hand-in-hand. That's often true but not always, which is where things break down. 
2. When starting to build class hierarchies, it's almost impossible to have enough foresight to get it right. The deeper the hierarchies grow and the more other modules come to depend on its specifics, the harder it is to change.
3. Sub classes come to depend on specific ways base classes further up the hierarchy implement things, in a way this breaks encapsulation.

### Solution
We avoid conflating sub-typing for polymorphism with implementation sharing for DRY!  
-> For polymorphism, we use interfaces (and avoid using default implementations)  
-> To achieve DRY, we compose objects that offer specific behaviour into the class requiring it.

Exceptions in the name of pragmatism are frequent though, especially in lower level code that other modules won't come to depend on, or when a very flat inheritance hierarchy (e.g. 1 level) is virtually guaranteed. 

See the [composition over inheritance deep dive](../background_and_deep_dives/engineering_concepts/composition_over_inheritance.md) for a worked example.

## Explicitness over Conciseness

### Examples:
1. **Configure IDE to suggest or require the `sealed` keyword** for classes without inheritors. This way we document the fact and are made aware when we change the design by being forced to remove the keyword. 

2. **Configure the IDE to require the `static` keyword for anonymous lambdas** that don't use a closure over a variable outside of its scope. This allows the compiler to treat it in an optimised way (reducing the load on the GC) and is in the spirit of avoiding premature pessimisation. 

3. **Never add implicit operators for dereferencing** (back to primitive type) for strongly-typed value-object wrappers --> need for for explicit dereferencing by calling `.Value` (or similar) on the Wrapper, eliminating accidental implicit cross-assignment between wrapper-types. I.e. implicit dereferencing pierces the wrapper's desired type-safety.

### Counter Example:

However there are limits to this principle, e.g. **Avoid implementing `IDisposable` when it's meaningless in practice** 

This came up with mobile service singletons in CheckMade. Only implement `IDisposable`/`IAsyncDisposable` when the disposal code is actively invoked by lifecycle management (e.g., foreground/background transitions).

Process-lifetime singletons on mobile do not implement disposal interfaces — the operating system reclaims all resources on process termination. 

Active resource management (stopping GPS listeners, disconnecting sockets) should use explicit domain methods (`Stop()`, `Disconnect()`) called from lifecycle handlers, not `Dispose()`.

## Depth vs Shortness of Functions 

Taking the Clean Code position ("the shorter the better" and "do one thing") as gospel leads to entanglement of functions and thus increased cognitive load compared to a single, longer but coherent function. 

A more useful framework is John Ousterhout's 'depth' which represents the ratio between a function's complexity (probably correlated by its length) and its interface's complexity. The bigger the ratio in favour of a simple interface, the more complexity the function hides and the more useful it therefore is for the overall design of the system. Shortness, then, is not the actual end-goal. 

## Dependency Injection

We apply Dependency Injection selectively rather than universally. Before deciding how to handle any potential dependency, we apply a necessity test: Can this be a pure function? If yes, we make it a static method, extension method, or local function rather than a class. 

If it needs to be a class, is it an implementation detail (value objects, simple business entities, local utilities, short-lived objects) or an architectural dependency? 

Implementation details can be directly instantiated with `new()` as they're stable collaborators that are genuinely part of the consuming class's natural object model. 

We use constructor injection for architectural dependencies: 
- external systems (databases, APIs, file systems), 
- cross-cutting concerns (logging, caching), 
- complex domain services requiring abstraction, 
- components where we need multiple implementations, or 
- cases requiring mocking for testing. 

Interfaces are justified only when we actually have polymorphic behaviour or need to mock for testing or wrap implementations in Decorators, Virtual Proxies (etc.) — but never solely to enable injection! Thus, when there is no interface, we simply register the concrete type. In Autofac, use `.AsSelf()`.

Overall, our goal with this approach is maintaining loose coupling and testability where it adds genuine value while avoiding the complexity trap of over-abstraction, unnecessary indirection, and the ["noun bias" problem](https://steve-yegge.blogspot.com/2006/03/execution-in-kingdom-of-nouns.html) where simple actions become wrapped in artificial object hierarchies.

See [Dependency Injection Pitfalls](./tech_specific/dotnet_ecosystem/pitfalls_di.md).

### DI Container Libraries

The preceding discussion covers the *technique* of DI. For .NET projects that need a DI container, `Autofac` is a sensible default (see [Why Autofac](https://mattburke.dev/why-autofac/)). We avoid 'sophisticated use' where regular business logic can do the job.

Choose a lifetime for each service based on its semantics and thread-safety requirements. For request-based backends, scoped is a useful starting point. [DI lifetime rationale](../background_and_deep_dives/dotnet_ecosystem/di.md#service-lifetimes) · [Avoid captive dependencies](./tech_specific/dotnet_ecosystem/pitfalls_di.md#avoid-captive-dependencies)

Resolve services at the composition root. Use constructor injection in application code so required dependencies are visible in the type's contract.

See [manual wiring and containers](../background_and_deep_dives/dotnet_ecosystem/di.md#manual-wiring-and-containers) for the rationale for using a container.

## Aspect-Oriented Programming (AOP)

Sounds great in theory, but is prone to over-engineering in practice. For most typical cross-cutting concerns (like *logging*, *error handling*, *validation*, *security*...), it's easier to stick to very specific and local/targeted implementations. *Auditing* usually comes 'for free' when a project uses Event Sourcing for persistence.

Caching (e.g. for Repositories) has been one of the few examples, where AOP came in handy. We restrict ourselves to AOP by Design. Reserve dynamic interception and compile-time weaving for legacy projects.

## Optimisation/Pessimisation

Avoid both: premature optimisation and pessimisation. 

### Avoid Optimisation 

Only implement performance-related optimisations that in any way increase code complexity or decrease its readability based on thorough performance measurements and understanding critical path / actual bottlenecks. 

### Avoid Pessimisation 

However, also avoid unnecessary and obvious performance penalties when C# makes it possible to implement things more intelligently without decreasing code readability. This requires a deep and complete knowledge of the language. Examples: 
- Use the optimal .NET collection type for the use case (see e.g. [perf implications of immutable collections](../background_and_deep_dives/dotnet_ecosystem/immutable_collections_in_dotnet.md#3-performance-implications))
- Where possible, prefer local methods over lambdas with closures or a chain of private methods: this increases compiler optimisation (see section 14.1.2 (pp. 420) in 'C# in depth 4th Ed.')

## Cultural Sensitivity

### 1) Developer-facing

#### Exception & Debug messages
In exception messages, `Debug.Assert()`, `.WriteLine()` (or similar) calls: 

Wrap interpolated strings in `FormattableString.Invariant()` when they contain culture-sensitive parameters: dates, times, or decimal numbers. 

For multi-line messages with concatenation, wrap only the portions that require invariant formatting.

Example:

```csharp
Debug.WriteLine(
       $"Processing update {update.Id} " +
       Invariant($"at {timestamp:u} with {count} items"));
```

Note: Wrapping concatenated interpolated strings in a single `Invariant()` won't compile, because the concatenation converts each part to `string` before `Invariant()` can process it into `FormattableString`. This is why you wrap individual portions rather than the entire concatenated expression.

#### Logging
In projects that use `ILogger` with `Serilog`, structured log properties use `CultureInfo.InvariantCulture` by default when rendered. Stick to the structured logging syntax.

#### UiStrings
`UiString`s sometimes need to be exposed to developers. The `UiString.GetFormattedEnglish()` therefore uses `CultureInfo.InvariantCulture` in its `string.Format()` call.

#### Line Breaks
- For source code and other text files, enforce Unix-style LF line endings via each repository's `.gitattributes` using `eol=lf`. `CRLF` thus shouldn't ever sneak into our repos.
- - We explicitly do not have any need for `Environment.NewLine` instead keep using `\n`, see [CheckMade example](https://github.com/CheckMadeLtd/CheckMade/issues/248#issuecomment-3707222335) (no public access)

#### US vs. UK English
- Across our repositories we stick to US English for consistency of spelling with most software libraries.
- The default for user-facing English is UK English (US English would have to be introduced as a separate language via resource file)

### 2) User-facing 

`UiTranslator.Translate()` deliberately doesn't specify any `CultureInfo` in its call to `string.Format()`. This defaults to `CultureInfo.CurrentCulture`, formatting numbers, dates, etc. according to the user's environment settings, which is what we want.

### Machine-readable text

When another component parses a formatted number or date, use the format its contract requires. For culture-neutral formats, use `CultureInfo.InvariantCulture` or `FormattableString.Invariant()`. For example, a geometry parser that expects `0.50` can reject `0,50` produced under German culture.

