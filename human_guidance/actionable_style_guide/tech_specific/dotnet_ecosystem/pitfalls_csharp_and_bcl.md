# C# and .NET Base Class Library Pitfalls

- [C# and .NET Base Class Library Pitfalls](#c-and-net-base-class-library-pitfalls)
  - [Use DateTimeOffset for TimeStamps](#use-datetimeoffset-for-timestamps)
  - [Equality Protocols](#equality-protocols)
    - [Example Scenario-1: Overriding default equality semantics for `class`](#example-scenario-1-overriding-default-equality-semantics-for-class)
    - [Example Scenario-2: Parameterised Equality](#example-scenario-2-parameterised-equality)
    - [Example Scenario-3: Operand can be null](#example-scenario-3-operand-can-be-null)
    - [Example Scenario-4: Implementing `IEquatable<T>` for Performance](#example-scenario-4-implementing-iequatablet-for-performance)
  - [Avoid switch expressions for instance creation based on runtime type parameter](#avoid-switch-expressions-for-instance-creation-based-on-runtime-type-parameter)
  - [LINQ to Objects: Inefficient Subqueries / SelectMany (Inner Joins)](#linq-to-objects-inefficient-subqueries--selectmany-inner-joins)
  - [Creating Validated Value Objects](#creating-validated-value-objects)
    - [Avoid `struct`](#avoid-struct)
    - [Basic validation in `record class`](#basic-validation-in-record-class)
    - [Complex validation not possible with `record class`](#complex-validation-not-possible-with-record-class)
  - [Accidental snapshot view of ReadOnlyCollection](#accidental-snapshot-view-of-readonlycollection)
  - [Trace.Assert in Production Code](#traceassert-in-production-code)
  - [Asynchronous Completion](#asynchronous-completion)


## Use DateTimeOffset for TimeStamps

This is about preventing confusion between relative local time and an absolute, actual moment in time. To represent the latter, which is usually what we want to do:

1. Use `DateTimeOffset` instead of `DateTime` in code
2. Use `timestamptz` instead of `timestamp` in PostgreSQL

Example from CheckMade where this went wrong before switching from `DateTime` to `DateTimeOffset`:

```csharp
var allCurrentInteractive = 
    allInteractiveIncludingNewInput
        .Where(i => i.TimeStamp > cutOffDate)
        .ToList();
```

Bug would have also been fixed by adding `.ToUniversalTime()` to both `DateTime` instances, but using `DateTimeOffset` consistently for instants is the more universal solution.

## Equality Protocols

>*C# 12 in a Nutshell* has an excellent section on this on pp. 344. 

`==` is the default and leads to high performance thanks to compile-time resolution. For classes it uses referential equality, for records structural value equivalence. However, there are very specific scenarios where it's necessary to instead use `.Equals()` - with some pitfalls to avoid...

### Example Scenario-1: Overriding default equality semantics for `class`

One of the main ones is when we override a type's default equality semantics. 

When overriding `Equals()` for a class, the idiomatic pattern is:
- Continue using `==` and `!=` for referential equality (i.e. don't override it) to conform to dev's expectations for what these operators mean
- Use `.Equals()` for the new value equivalence. 

### Example Scenario-2: Parameterised Equality

e.g. when ued with `string`, `.Equals()` allows for parameters (e.g. to determine the case sensitivity).

### Example Scenario-3: Operand can be null

When the operand of `.Equals` can be null, use the static `object.Equals()` method (there should be a compile-time warning anyway). 

### Example Scenario-4: Implementing `IEquatable<T>` for Performance

When overriding equality semantics for a class, implementing `IEquatable<T>` is generally a good idea. It allows collections like `HashSet<T>`, `Dictionary<TKey, TValue>`, and LINQ methods like `Distinct()` and `Contains()` to use strongly-typed equality checks, avoiding the boxing overhead (for value types) and casting overhead that comes with routing through `object.Equals()`.

**Pitfall**: The type parameter `T` in `IEquatable<T>` must be an **exact match** for the compile-time type used by collections. The CLR looks specifically for `IEquatable<YourType>` when creating the default equality comparer via `EqualityComparer<T>.Default` and does not work with covariance/contravariance in this case. 

This has important implications for inheritance hierarchies:

```csharp
// This WON'T provide performance benefits
public class LiveEvent : Entity, IEquatable<Entity>  // ❌ Base type
{
    public bool Equals(Entity? other) => OurCustomEntityEquals(other);
}

// This WILL provide performance benefits  
public class LiveEvent : Entity, IEquatable<LiveEvent>  // ✅ Concrete type
{
    public bool Equals(LiveEvent? other) => OurCustomEntityEquals(other);
}
```

In the first example, `HashSet<LiveEvent>` looks for `IEquatable<LiveEvent>`, doesn't find it, and falls back to `object.Equals()` - but neither compiler nor ReSharper warn about this!! The `IEquatable<Entity>` implementation is never used for collection operations, defeating the purpose of the interface.

**==>**: Always implement `IEquatable<T>` where `T` is the concrete type itself, not a base type.

## Avoid switch expressions for instance creation based on runtime type parameter

For instance creation depending on a type parameter only known at runtime (e.g. the 'last selected facility' when construction an issue), the initially obvious, static, type-safe approach would be to switch on the type and return a corresponding instance. The problem with that: the clauses in the switch expression would need to be maintained across the codebase whenever a new sub-type is added. This is error-prone and will lead to exceptions thrown from the default clause.

Instead, use `Activator.CreateInstance()` which works as long as the sub-types all either have a parameterless constructor or constructors with the same parameters (these can then be added to CreateInstance())!

This is the canonical case where the use of reflection is well justified.

## LINQ to Objects: Inefficient Subqueries / SelectMany (Inner Joins)

Applies only when using LINQ with local collections (rather than e.g. with EF Core). 

- When using an uncorrelated subquery in LINQ, it would get executed for each iteration of the outer query. 
  - --> Extract the subquery to avoid this repetition (see Nutshell-12, pp. 439-441)
- Similarly, when performing an inner join between two collections, `SelectMany` (i.e. `from a in b from x in y where...` in query syntax) the entire inner collection is repeatedly enumerated for each iteration in the enumeration of the outer collection. 
  - --> Use `Join` (or `GroupJoin` for nested result or when 'Left Outer Join' is needed) instead of `SelectMany` (see Nutshell-12, pp. 492-494)

## Creating Validated Value Objects 

### Avoid `struct`

A `record struct` always implements an implicit, parameterless constructor / always allows for a zeroed-out instance, where all members have their `default` value. This bypasses any validation logic we put in and is thus not suitable for scenarios where value object instances (like `EmailAddress`) must have a non zero/default value. 

A `struct` reduces pressure on the GC. For most DDD value objects, the allocation cost is unlikely to be a bottleneck.

Instead, use `record class`, which gives DDD value objects the expected validity semantics.

### Basic validation in `record class`

See CheckMade's `EmailAddress` for an example.

Any validation of values used to set properties of a `record` must be implemented in the `init` body of the property, rather than just the record's constructor, to ensure that the validation logic also triggers when setting the property during non-destructive mutation with `with`. Needs the explicit declaration of a backing field.

If offering a convenience constructor, that constructor must set the property rather than the backing field, in order to not bypass the validation logic contained in the `init` body. 

If a valid instance of the record must have property x set to a value, make it `required`, and any convenience constructor then needs the attribute `[SetsRequiredMembers]`. 

The compiler trusts `[SetsRequiredMembers]`. Check that every required member is assigned through its normal validation path.

If the field/property are of a non-nullable reference type (e.g. `string`), the field must be initialised with `= null!` to suppress a compiler warning in the convenience constructor. 

### Complex validation not possible with `record class`

CheckMade's `LiveEventCore` uses a standard `class` because there is no way to reconcile the language-supported non-destructive mutation via `with`, with the need for validating the relationship between multiple properties (in this case `EndDate` must be after `StartDate`).

Using `init` bodies as in the basic validation pattern described above does NOT work, and would pass the following test, because during construction of `event2`, the new `StartDate` is compared to the old `EndDate`: 

```csharp
    [Fact]
    public void CreateNewLiveEventCore_Throws_DespiteValidDates()
    {
        var event1 = new LiveEventCore(
            new LiveEventId(Guid.Empty),
            "name",
            new DateTime(2025, 1, 1),
            new DateTime(2025, 2, 2));

        Action createEvent2 = () =>
        {
            var event2 = event1 with
            {
                StartDate = new DateTime(2025, 3, 12),
                EndDate = new DateTime(2025, 3, 15)
            };
        };

        Assert.ThrowsAny<Exception>(createEvent2.Invoke);
    }
```

Only validating in the `init` of the `EndDate` works, but only if callers always set new `StartDate` and `EndDate` in their `with` statement in this exact order, which the producer obviously cannot guarantee.

Overriding the copy constructor is also no solution as the copy constructor only provides a copy of the original. The new values provided by `with` are set afterwards in compiler-generated code outside the control of the copy constructor.

The resulting `class` can be brought closer to `record` semantics by overriding `Equals()` from default referential equality to structural/value equality (see [section on Equality](#equality-protocols) above).

## Accidental snapshot view of ReadOnlyCollection

When wanting to expose an `ISet` across class boundary as a non-castable `ReadOnlyCollection` (see [article](../../../background_and_deep_dives/dotnet_ecosystem/immutable_collections_in_dotnet.md#1-nuanced-review-of-immutability-in-c) on immutable collections), CheckMade first tried this approach, because there was no `AsReadOnly()` extension for an `ISet` in .NET 9:

```csharp
    private readonly HashSet<IZone> _zones;
    public IReadOnlyCollection Zones = _zones.ToList().AsReadOnly()
```

This worked in terms of the read-only guarantees, **but it broke the caller's live-view of the data** because `.ToList()` (or `.ToArray()`) create a snapshot. This defeats the semantics of `ReadOnlyCollection` and could have lead to subtle bugs in callers (e.g. a live-view in a future U.I.). For a live view, expose it instead as `IReadOnlySet` (introduced in .NET 9) with `AsReadOnly()` called on an `ISet` (possible since .NET 10).

## Trace.Assert in Production Code

**Problem**: Using `Trace.Assert()` for precondition checking creates uncontrolled failures that bypass the application's normal exception handling, potentially causing process termination in cloud environments and cascading failures (e.g., Telegram retry loops when HTTP responses aren't returned). It also creates a parallel diagnostic stream separate from the application's `ILogger` infrastructure.

**Solution**: Use guard clauses with exceptions for all precondition/invariant checking. See [Assertions vs. Exceptions in Practice](../../coding_principles.md#assertions-vs-exceptions-in-practice) for the full guidance.

## Asynchronous Completion

When an operation often completes synchronously, consider returning a completed task directly. Check whether callers depend on exceptions being delivered through the task. Consider `ValueTask<T>` for a frequently synchronous hot path where allocation matters.

In context-independent library code, apply `ConfigureAwait(false)` to each applicable await. Each await makes its own context-capture decision. UI code that needs to update bindings should resume on the UI thread or dispatch those updates explicitly.

