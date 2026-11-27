# Dependency injection and lifetimes

- **Dependency direction:** Consumers can depend directly on concrete types in an inner layer. Introduce an interface for substitutable infrastructure, polymorphism or a needed test double. Register concrete services by type when no abstraction is needed.

## DI Necessity Test
- Can be pure function → static/extension method or local function
- Implementation detail (e.g., value objects, simple entities, local utilities) → instantiate with `new()`
- Architectural dependency (e.g., external systems, cross-cutting services or collaborators that need test doubles) → constructor injection
- Need polymorphism or mocking → define an interface. Otherwise register the concrete type directly.

Prefer a delegate for a simple single-operation abstraction.

## DI Anti-Patterns

| Anti-Pattern                                           | Solution |
|--------------------------------------------------------|---|
| `IEnumerable<T>`, `Func<T>`, `Lazy<T>` in constructors | Composites or concrete service |
| Factory just passes runtime args                       | Method injection |
| 5 or more constructor dependencies                     | Extract facade or reconsider design |
| ServiceLocator pattern (except in Composition Root)    | Always constructor injection |
| Singleton holds a scoped service (captive dependency)  | Keep the consumer within the service's scope |

**Fire-and-forget work after a request.** Resolving from a disposed request scope can throw `ObjectDisposedException`. Constructor-injected scoped services can also be disposed by then. Queue work that outlives the request and resolve scoped dependencies in a worker-owned scope.

**Captive dependencies.** A singleton factory can retain a scoped repository and its stale cache across requests. Scope the consumer with its dependency or resolve that dependency within each unit of work.

**IDisposable:** Don't implement when meaningless. Process-lifetime singletons don't need disposal — use explicit domain methods such as `Stop()` or `Disconnect()` instead.
