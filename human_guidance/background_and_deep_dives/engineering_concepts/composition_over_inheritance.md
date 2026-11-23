# Composition Over Inheritance: Beyond the Basics

Inheritance can couple a subclass to calls made inside its base class. In this example, `MyCollection` exposes virtual `Add` and `AddAll` methods.

```csharp
public sealed class CountingCollection : MyCollection
{
    public int Count { get; private set; }

    public override void Add(string element)
    {
        base.Add(element);
        Count++;
    }

    public override void AddAll(string[] elements)
    {
        base.AddAll(elements);
        Count += elements.Length;
    }
}
```

This approach creates tight coupling between base and derived classes. If the base class implementation of `AddAll` changes to call `Add` internally, the derived class would double-count items when `AddAll` is called.

A composition-based approach resolves this:

```csharp
public sealed class CountingCollection
{
    private readonly MyCollection _collection = new();

    public int Count { get; private set; }

    public void Add(string element)
    {
        _collection.Add(element);
        Count++;
    }

    public void AddAll(string[] elements)
    {
        _collection.AddAll(elements);
        Count += elements.Length;
    }
}
```

The underlying collection can change how it implements bulk addition while keeping its public contract. A test of the wrapper can call `Add` and `AddAll` and assert `Count` using the real collection.

We use both techniques e.g. in `LiveEvent`. Its `Entity<LiveEventId>` base provides shared identity and equality, and it uses a `LiveEventCore` to hold the event details. See [composition over inheritance in the style guide](../../actionable_style_guide/coding_principles.md#composition-over-inheritance).
