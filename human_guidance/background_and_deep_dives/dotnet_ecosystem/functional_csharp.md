# Functional Programming in C#

## Additional Background on Mixed Paradigm Approach

Although an isolated pure-logic module could be written in F# within the same .NET solution, we prefer exclusive use of C# to keep one language to build, debug, and maintain.

For example, the custom `General.LanguageExt` library provides `Result<T>` and a small set of combinators. Adopting the third-party [LanguageExt](https://github.com/louthy/language-ext) library would add a dependency and a larger API for the team to learn. See the [functional style guide](../../actionable_style_guide/functional_style.md#the-mixed-paradigm-approach) for how we use functional techniques within C#.

A mixed-paradigm approach builds on C#’s strengths and uses functional techniques where they make code easier to read and maintain.

## Where composition needs help

C# translates a query expression into method calls such as `Select` and `SelectMany`. `SelectMany` overloads let a query mix steps that return `Result<T>` with steps that return `Task<Result<T>>`. Combining a result with a different wrapper requires code that defines how the two types fit together. An explicit conversion or a local `Match` keeps that code at the point where it is needed. Keep the overloads small in number so the path from one step to the next is easier to follow in a debugger. [C# query expression translation](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/expressions#12233-query-expression-translation)

## Optional values

We avoid using a custom `Option<T>` and instead rely on C#'s nullable types for ordinary optional values. That prevents the need to wrap a value in `Some` or unpack it with `Match` just to check whether it was present. The compiler already tracks nullable references and the debugger shows `null` directly.

## Business failures and exceptions

We use a custom `Result<T>` for expected business failures, such as a request rejected by a domain rule. The caller receives a failure it can handle and an error message it can show the user. We don't wrap exceptions because it puts unexpected failures on that same path. Callers would have to inspect the result to tell the two apart, and the normal logging and monitoring pipeline could miss an exception unless a caller rethrew it. System faults and broken contracts should use the normal exception path. [Result usage in the style guide](../../actionable_style_guide/functional_style.md#resultt-and-rop)
