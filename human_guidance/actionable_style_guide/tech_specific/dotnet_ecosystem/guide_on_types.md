## Guide on Types: Class/Struct/Record

C# offers a rich selection of types and it may not always be obvious how to choose best to support our FP-oriented, [mixed paradigm approach](../../../background_and_deep_dives/dotnet_ecosystem/functional_csharp.md#additional-background-on-mixed-paradigm-approach) to programming. Leaving aside fairly clear cut types like `interface` and `enum`, the following guide will help us choose appropriately between `class`, `struct`, `record`, `record struct` and the use of the `readonly` modifier on structs.

This guide is based on the underlying insight of the orthogonality between these keywords (as reflected in the following tables).

### The 6 Possible Permutations

|           | class | struct | readonly struct |
|-----------|-------|--------|-----------------|
| default   | d-c   | d-s    | d-rs            |
| record    | r-c   | r-s    | r-rs            |

### Defining Features


| | Memory allocation | Equality semantics | Immutability: Type | Immutability: Non-destructive mutation | Immutability: Compile time | Immutability: Run time |
|------|-------------------|-------------------|------|-------------------------|--------------|----------|
| **d-c** | heap (reference type) | Reference equality | None | n/a | n/a | n/a |
| **d-s** | stack (value type) | Structural equality | None | n/a | n/a | Defensive copying when passed, accessed or boxed |
| **d-rs** | stack (value type) | Structural equality | Shallow | n/a | No modification of instance fields possible | Referenced objects can still mutate |
| **r-c** | heap (reference type) | Structural equality | Init-only props by default only | Convenient via `with` expression | Init-only props enforced (if used) | n/a |
| **r-s** | stack (value type) | Structural equality | None | Convenient via `with` expression | n/a | Defensive copying when passed, accessed or boxed |
| **r-rs** | stack (value type) | Structural equality | Shallow | Convenient via `with` expression | No modification of instance fields possible | Referenced objects can still mutate |

Notes:
- Structs go on the stack only if they are not a member of a reference type. In that case they are stored on the heap together with its home object. 
- All record types are pure compile-time constructs. They compile down to regular classes or structs plus additional synthesised convenience members (like `ToString()` for pretty printing, a deconstructor, and the methods needed for non-destructive mutation).
- Careful: counter-intuitively, `record structs` are fully mutable when not used with the `readonly` keyword. 

### Mutually exclusive cases

On .NET 11 and later, [C# 15](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15) offers two ways to model a fixed set of alternatives. For example, an approval carries a reference and a rejection carries a reason. With `union Decision(Approved, Rejected);`, each case owns its data. A single record with two optional fields would also admit both fields at once. An enum suffices when only the label varies.

A `closed` base class or record fits cases that share state or behaviour through inheritance. All direct subclasses belong to the declaring assembly. In either design, an explicit `switch` arm per case lets the compiler flag a missing case when the model grows. One subtlety of a [native union](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/union) is that its default value can contain `null` even when every case is non-nullable.

