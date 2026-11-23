# Collection contracts

When exposing a collection, check element mutability, whether membership is live or fixed, and whether callers should see operations that return modified copies.

- Collections in entities: `HashSet<T>` internally for "no duplicates" invariant;
- Locally scoped, never passed out → mutable `List<T>`, `Dictionary<K,V>`
- Live view (single-threaded or synchronised) → wrap the original with `.AsReadOnly()` and expose `IReadOnlyList<T>`/`IReadOnlySet<T>`. The interface alone allows a cast back to the original type.
- Stable snapshot or unsynchronised cross-thread reads → use an immutable collection and check element mutability separately. Cache content hashes only when equality-relevant state is stable. Wrap an immutable list in `ReadOnlyCollection` when the API should hide operations like `Add` that return a modified copy.
- Optimised read-only lookup → `FrozenSet<T>` / `FrozenDictionary<K,V>`
- Batch mutations on immutable types → use `Builder` (e.g., `ImmutableList<T>.Builder`) before converting back to immutable
- Prefer `ImmutableArray<T>` for read-heavy snapshots with rare writes. Its updates copy the array, and `ImmutableList<T>` writes can be much slower than `List<T>` writes.
- Method parameters: accept `IEnumerable<T>` (don't constrain callers); materialize internally with `ToArray()`/`ToList()` when multiple passes are needed. Use `IReadOnlyList<T>` only when indexing or `.Count` is semantically required by the contract.

**Snapshot trap.** Calling `.ToList()` or `.ToArray()` before wrapping snapshots the membership. The `ISet<T>` overload of `.AsReadOnly()` requires .NET 10 or later.

## Dictionary Initialisation
Use succinct indexed syntax: `[3] = "three"` instead of `{ 3, "three" }`.
