
# Style-Guide: Functional Style in OOP World

- [Style-Guide: Functional Style in OOP World](#style-guide-functional-style-in-oop-world)
  - [The Mixed Paradigm Approach](#the-mixed-paradigm-approach)
    - [Practical Limits of Functional C#](#practical-limits-of-functional-c)
  - [Custom FP Extensions](#custom-fp-extensions)
    - [`Result<T>` and ROP](#resultt-and-rop)
      - [Additional background](#additional-background)
    - [FP Extension Methods](#fp-extension-methods)

## The Mixed Paradigm Approach

Across our repositories, we take a mixed paradigm approach, using OOP for domain modelling and system organisation at the larger scale (SOLID, Dependency Injection, etc.) while borrowing heavily from FP for implementation details (e.g. immutable value types, most methods are pure functions, etc.).

This approach allows us to benefit from decades of best practices and patterns for using OOP in the Enterprise context, while gaining many benefits of functional programming. As John Carmack argued so well in [this article](http://sevangelatos.com/john-carmack-on/), there are incremental benefits to be gained from moving towards functional style coding even within a traditional OOP language! 

See [why we use a mixed paradigm in C#](../background_and_deep_dives/dotnet_ecosystem/functional_csharp.md#additional-background-on-mixed-paradigm-approach).

### Practical Limits of Functional C#

While we embrace functional programming concepts in C#, it's important to recognize the language's limits. C# wasn't designed as a functional-first language, which creates practical boundaries for how far to push functional techniques.

Techniques such as currying can make it harder for mainstream C# developers to read the code and step through it in a debugger.

Instead, we mostly limit ourselves to those functional constructs that have native language support, e.g.:

- [Immutable data using records](./tech_specific/dotnet_ecosystem/guide_on_types.md#defining-features)
- [Immutable collection](../background_and_deep_dives/dotnet_ecosystem/immutable_collections_in_dotnet.md) types
- LINQ for collection processing / transformation pipelines
- Higher-order functions where appropriate
- Switch Expressions
- Pattern Matching
- Extension Methods (for fluent interfaces)

CheckMade illustrates this approach with just a few lightweight FP extensions, described below.

## Custom FP Extensions

### `Result<T>` and ROP

The `Result<T>` monad was added to support wrapping user-facing business errors into a method's return type. By overloading `SelectMany()`, `ResultExtensions` allow for monadic composition via LINQ comprehension/query syntax, which comes in handy when multiple methods processing a user's input (each of which may return an error) are chained together - see [Railway Oriented Programming](https://fsharpforfunandprofit.com/rop/) (ROP).

Hint: when a need arises to inspect values in the middle of a ROP chain, e.g. with step-through debugging, the `Tap()` extension comes in handy: its side-effecting action delegate makes for a natural breakpoint!

#### Additional background 
- Our `Result<T>` is implemented in such a way that it represents an elevated type which follows all three [monadic laws](https://wiki.haskell.org/index.php?title=Monad_laws) (just as `Task<T>` and `IEnumerable<T>` do).
- Reserve `Result<T>` for expected business failures that users can recover from. Use exceptions for system faults and broken contracts. [Why we keep exceptions outside results](../background_and_deep_dives/dotnet_ecosystem/functional_csharp.md#business-failures-and-exceptions)
- Prefer C#'s native nullable types for optional values and members. [Why we use native nullable types](../background_and_deep_dives/dotnet_ecosystem/functional_csharp.md#optional-values)

  
### FP Extension Methods

We provide a range of custom FP language extensions to allow elegant composition of functions and transformations. These can be found in the `General.LanguageExt.Fp.Extensions` namespace with very descriptive xml-docs. Examples are `Tap()`, `Apply()` and `Compose()`.
