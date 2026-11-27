# Refactoring and type organisation

- Look beneath repeated log messages or identical new boilerplate across callers for a responsibility with a missing owner. When extracting recurring logic, such as an API call, parser, transformation or formatting operation, give the shared logic a single owner.
- **Separate business logic from low-level concerns.** Low-level operations such as HTTP requests, file I/O and serialization belong in reusable modules, not interleaved with domain logic.
- **A class must do what its name says — nothing more.** For example, `ProductAttributesJson` handles product attribute serialization, not generic JSON parsing or string manipulation. Generic capabilities such as parsing JSON arrays or matching brackets belong in general-purpose utility modules. This natural grouping aids discoverability — when adding new functionality, you look in the place it belongs, find what already exists, and avoid reinventing it.
- **Avoid premature optimisation** — only optimise based on measurements and understanding of the critical path. But also avoid premature pessimisation — use optimal collection types, prefer local methods over closures, etc.

## Large Type Organization
- Split large types into partials named `Type.Feature.cs` (e.g., `User.Validation.cs`).
- Place extension methods in `Extensions.*.cs` files.

## Local Methods
Prefer local methods over lambdas with closures or chains of private methods — enables compiler optimisation (avoids closure allocations, reduces GC pressure).
