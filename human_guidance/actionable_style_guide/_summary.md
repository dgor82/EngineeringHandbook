
# Style Guide Overview

**A pragmatic & opinionated guide to SME enterprise application development in C#**

## Philosophy 

This guide describes the style we aim for across our internal repositories. It is written for upper-intermediate to advanced C# developers working on small-to-medium enterprise applications and assumes familiarity with OOP, DDD and basic FP concepts.

## Highlights

The set of approaches and paradigms described below help guide our development process towards elegant and maintainable code. We are hoping/attempting to thereby avoid the complexity trap that so easily besets software projects.

- OOP and [SOLID](coding_principles.md#solid-principles) for the organisation of the system but with [functional style code](functional_style.md#the-mixed-paradigm-approach) (i.e. avoiding imperative code where possible)
- [Continuous Refactoring and Simple Design](engineering_practices.md#continuous-refactoring--simple-design)
- [Domain-Driven Design](engineering_practices.md#domain-driven-design-ddd)
- Clean Architecture (modular monolith / dependency inversion / [dependency injection](coding_principles.md#dependency-injection)...)
- [Vertical Slicing](engineering_practices.md#vertical-slicing)
- [Design by Contract (DbC)](coding_principles.md#design-by-contract) mostly on the outer edges of modules
- C# Nullable Reference Types enabled
- [Explicitness over conciseness](coding_principles.md#explicitness-over-conciseness)
- [Composition over inheritance](coding_principles.md#composition-over-inheritance)
- Very limited use of [Aspect-Oriented Programming (AOP)](coding_principles.md#aspect-oriented-programming-aop)
- Avoiding premature [optimisation & pessimisation](coding_principles.md#optimisationpessimisation)
- Comprehensive [test coverage](testing.md#test-types-taxonomy) (unit & integration tests)
- [Desktop and mobile UI design](ui_design.md) and [Avalonia pitfalls](tech_specific/dotnet_ecosystem/pitfalls_avalonia.md)

See [background and deep dives](../background_and_deep_dives/_intro.md) for the reasoning behind these practices.

## Sources of Inspiration 

### Engineering Practices

- [The Agile Manifesto](https://agilemanifesto.org)
    - As fully explained in: [Clean Agile](https://www.goodreads.com/book/show/45280021-clean-agile)
- [Manifesto for Software Craftsmanship](http://manifesto.softwarecraftsmanship.org)
    - As fully explained in: [The Software Craftsman](https://www.goodreads.com/book/show/23215733-software-craftsman-the)
- [Extreme Programming (XP)](https://www.goodreads.com/book/show/67833.Extreme_Programming_Explained)

### General Programming Principles & Patterns

- [The Pragmatic Programmer](https://www.goodreads.com/book/show/4099.The_Pragmatic_Programmer)
- [Domain-Driven Design](https://www.goodreads.com/book/show/179133.Domain_Driven_Design)
- [Effective Software Testing: A developer's guide](https://www.goodreads.com/book/show/59796908-effective-software-testing)
- [Trunk Based Development](https://trunkbaseddevelopment.com/5-min-overview/)
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html)
- [Public vs. Published Interfaces (Martin Fowler)](https://martinfowler.com/ieeeSoftware/published.pdf)
- [Clean Code](https://www.goodreads.com/book/show/3735293-clean-code)
- Clean Architecture
    - [Summary](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
    - [Full Book](https://www.goodreads.com/book/show/18043011-clean-architecture)
- [The Pragmatic Programmer](https://www.goodreads.com/book/show/4099.The_Pragmatic_Programmer)
- [A Philosophy of Software Design vs Clean Code](https://github.com/johnousterhout/aposd-vs-clean-code/blob/main/README.md?utm_source=substack&utm_medium=email)
- [C# in a Nutshell](https://www.goodreads.com/book/show/195616085-c-12-in-a-nutshell)
- [Dependency Injection in .NET](https://www.goodreads.com/book/show/35055958-dependency-injection-in-net)
- [Destroy All Software (Gary Bernhardt)](https://www.destroyallsoftware.com)

### Functional Programming 

- [Functional Programming in C#](https://www.goodreads.com/book/show/31550964-functional-programming-in-c)
- [Functional Programming with C#](https://www.goodreads.com/book/show/79735449-functional-programming-with-c)
- [Domain Modeling Made Functional: Tackle Software Complexity with Domain-Driven Design and F#](https://www.goodreads.com/book/show/34921689-domain-modeling-made-functional)
- [FP vs. OO (by Uncle Bob)](https://blog.cleancoder.com/uncle-bob/2018/04/13/FPvsOO.html)
- [John Carmack on Functional Programming in C++](http://sevangelatos.com/john-carmack-on/)
- [Railway Oriented Programming (by Scott Wlaschin)](https://fsharpforfunandprofit.com/rop/)
