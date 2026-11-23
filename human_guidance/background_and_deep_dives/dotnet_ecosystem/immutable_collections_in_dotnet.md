# Immutable Collections in C#

In line with FP, we care about immutability of our collections...

## 1. Nuanced Review of Immutability in C#

There are three aspects of immutability in a collection that are completely orthogonal and thus need to be treated separately. Let's explore by starting out with the seemingly obvious choice of `ImmutableList<T>` (for which simpler alternatives often suffice)...

**Aspect-1: Immutability of Items** 

An `ImmutableList<T>` can hold mutable items. We default to record classes for immutable items. Their generated positional properties are `init`-only, which gives shallow immutability. Referenced objects can still change. A property with `private set` can also change after initialisation because code inside the type that defines it can still call its setter.

**Aspect-2: Immutability of the Collection Object**

Developers can still call `.Add()` or `.Remove()` on an `ImmutableList<T>` for non-destructive mutation. This protects the underlying (original) object which helps e.g. with thread safety and often is one of the main objectives.

**Aspect-3: Conceptual Immutability of the Collection**

What if the intended immutability is mainly about protecting against developers' ability to perform non-destructive mutation? That might be called for in case the collection represents some immutable concept whose integrity must be preserved throughout an application's lifetime (e.g. a fixed menu of operations). 

In this case having `ImmutableList<T>` as the underlying type is not sufficient and the API needs to, at least, expose / return it via the `IReadOnlyList<T>` interface, which doesn't offer developers mutation methods. 

Beware however, that this still offers no guarantee, because the consuming developer can simply cast back to `ImmutableList<T>`, making mutation methods available again. When a real guarantee of this kind is needed, the underlying collection would have to be wrapped in `ReadOnlyCollection`/`ReadOnlySet` - now the same attempt to cast throws an `InvalidCastException`. 

## 2. Sensible Defaults (Avoiding Cargo Cult)

The distinctions introduced above lead to the imperative to understand where we actually need 'immutability' - and apply it at the right levels. This helps avoid premature pessimisation in terms of the involved performance penalties. 

Local collections can remain mutable when they stay within the module and have no concurrent access - these are implementation details. It's a default scenario for request-scoped objects in a business application.

When consumers across a module boundary need a live view and access to the underlying collection is single-threaded or synchronised, use `ReadOnlyCollection<T>` or `ReadOnlySet<T>` (typically via `.AsReadOnly()`) and expose it as `IReadOnlyCollection<T>` or `IReadOnlySet<T>`, respectively.

The wrapper lets consumers see the producer's changes without copying the collection. Materialising the collection first [creates a snapshot](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_csharp_and_bcl.md#accidental-snapshot-view-of-readonlycollection).

There may be rare cases, however, where full immutability is necessary, e.g. if any one of the following applies:
- Guaranteed snapshot semantics are needed
- It cannot be ruled out that the consumer runs on a different thread than the producer (and no synchronisation is in place)
- Performance-optimised equality comparisons are required (once computed hash codes can simply be cached)

In such cases, we must also protect against accidental mutation in the producer and thus need to utilise any of the immutable collection types (like `ImmutableList<T>`) in addition to wrapping them in `ReadOnlyCollection`. That's when the following notes on performance become relevant... 

## 3. Performance Implications

Writing to and reading from an `ImmutableList<T>` is one to two orders of magnitudes slower than `List<T>`, for large collections this can be significant. If we know that no (or hardly no) writes are needed, an `ImmutableArray<T>` offers full, mutable read performance (and even more terrible write performance). 

If we need a Set or Dictionary instead of a List and no writing is needed then `FrozenSet` and `FrozenDictionary` offer highly optimised read performance and allow achieving 'aspect-3' without the need for wrapping in `ReadOnlyCollection`. 

When batch mutating any immutable type (e.g. in a loop), simply use the `Builder` before converting back to the immutable type. 

In conclusion, we carefully choose the appropriate type/patterns/tools in the spirit of avoiding premature pessimisation. 
