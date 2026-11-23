# Dependency Injection

Based on insights about Dependency Injection best practices from the book [Dependency Injection, Principles, Practices and Patterns](https://www.goodreads.com/book/show/35055958-dependency-injection-in-net).

## Manual wiring and containers

The main motivation for the use of a DI Container is avoiding manual object graph compositions which represent a repetition of the information already contained in constructors. Projects with suitable conventions can leverage auto-registration enabled by the `Convention over Configuration` pattern.

We considered Pure DI, where the composition root wires the entire object graph by hand. The compiler would catch mismatched constructor calls, and all the wiring would be visible in one place. With a container, some wiring errors show up only when the container tries to construct the graph.

We chose Autofac over Microsoft's built-in container because it made decorator and open-generic registrations easier to express and gave us more control over nested lifetime scopes. The smaller API of the built-in container was less of an advantage for the graphs we were assembling.

## Service lifetimes

We considered scoped and singleton as blanket defaults and settled on choosing a lifetime for each service. A request scope fits collaborators that share state for one request and releases their resources when it ends. A singleton avoids repeated construction, but it shares the same object and all the dependencies it retains across requests. A request-scoped dependency captured by a singleton can outlive the request that created it. A new instance per resolution fits services whose consumers each need their own short-lived object.

See the [style guide's DI rules](../../actionable_style_guide/coding_principles.md#dependency-injection) and [examples of captive dependencies](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_di.md#avoid-captive-dependencies). Further reading: [Autofac's guide to instance scope](https://autofac.readthedocs.io/en/latest/lifetime/instance-scope.html).
