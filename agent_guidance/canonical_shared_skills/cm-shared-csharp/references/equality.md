# Equality and comparers

**Equality protocols (scenario guide):**
- Overriding default equality on `class` → use `==`/`!=` for referential, `.Equals()` for value equivalence
- Parameterised equality (e.g., case-insensitive string) → `StringComparer` / custom `IEqualityComparer<T>`
- Operand can be null → use `object.Equals(a, b)` (null-safe)
- `EqualityComparer<T>.Default` looks for `IEquatable<T>` matching the collection's declared element or key type. For example, in a `HashSet<Order>`, `IEquatable<Entity>` alone misses that dispatch.
