# Dependency Injection Pitfalls

- [Dependency Injection Pitfalls](#dependency-injection-pitfalls)
  - [Avoid Captive Dependencies](#avoid-captive-dependencies)
  - [Avoid Capturing Request-Scoped Services in Background Work (Fire and Forget)](#avoid-capturing-request-scoped-services-in-background-work-fire-and-forget)
  - [Constructor and Factory Pitfalls](#constructor-and-factory-pitfalls)

## Avoid Captive Dependencies

e.g. Singletons that hold on to Scoped Services as in the following example.

The following factory was originally registered as a Singleton, out of habit for factories:

```csharp
internal class ToModelConverterFactory(
        IBlobLoader blobLoader,
        IHttpDownloader downloader,
        IAgentRoleBindingsRepository roleBindingsRepo,
        ILogger<ToModelConverter> logger)
    : IToModelConverterFactory
{
    public IToModelConverter Create(ITelegramFilePathResolver filePathResolver) =>
        new ToModelConverter(filePathResolver, blobLoader, downloader, roleBindingsRepo, logger);
}
```

However, it is constructed with the `roleBindingsRepo`, a scoped repository service including a cache.

**Symptom**

A user's initial authentication was not recognised by subsequent inputs, the bot kept asking for an auth token.

**Cause**

Even on new input i.e. new bot invocation, but on the same function lifecycle, the factory created a `ToModelConverter` using an outdated repository with an outdated cache.

**Insight**

A concrete instance of a Scoped Service will survive a new scope if it's referenced by a Singleton!! Hence the name 'captive dependency'.

## Avoid Capturing Request-Scoped Services in Background Work (Fire and Forget)

When the HTTP request ends, its DI scope is disposed. Background work can then throw `ObjectDisposedException` when resolving services from that scope or using captured request-scoped services, including constructor-injected ones. Create a new DI scope for the background work and resolve its dependencies there.

## Constructor and Factory Pitfalls

Sometimes referring to [Dependency Injection in .NET](https://www.goodreads.com/book/show/35055958-dependency-injection-in-net) (= 'DI PPP')

- Avoid leaky abstraction into constructor parameters (pp. 273 in DI PPP), e.g. using `IEnumerable<T>` (or other collection type) or `Func<>` or `Lazy<>` etc. in constructor injection
  - Does not apply when T is a pure data structure
  - Possible remedy: composites
- Where object creation depends on a simple runtime value, avoid use of the factory pattern (instead use method injection). Only use factories to encapsulate complex object creation logic. For examples, see [Review my use of factories](https://github.com/CheckMadeLtd/CheckMade/issues/315) (no public access)
- Constructors with more than 4 or 5 dependencies --> check for over-injection.
  - Possible remedy: facades
