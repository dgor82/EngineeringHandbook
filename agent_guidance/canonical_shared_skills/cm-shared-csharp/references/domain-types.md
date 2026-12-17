# Domain types and validation

Choose reference or value semantics first, then use a record when generated value equality and `with` fit. `init`, `readonly` and default `with` copies are shallow. Check mutable objects reachable through members.

- Value object needing validation → `record class` with init validation
- Simple value object → `record class` (positional syntax OK)
- Performance-critical or local tiny value, no validation → `readonly record struct`
- Entity (identity by ID) → `class`
- Strongly-typed value objects: wrapping primitives (e.g., FullName, EmailAddress); implicit operators only for construction (primitive → wrapper), never dereferencing; explicit `.Value` at boundaries. A raw `string` could be a URL, an email, a SQL query, or a person's name — nothing prevents mixing them up. And `name: string` is ambiguous: full name? first? last? Wrap values in meaningful types such as `FullName`, `EmailAddress`, `ProductId` or `Url`. This makes code self-documenting, prevents misuse, and gives a natural home for validation and formatting.
- Avoid: `record struct` without `readonly` (counter-intuitively mutable);
- Avoid: `struct` for validated value objects (allows invalid default state)

## Mutually exclusive states and outcomes

For projects targeting .NET 11+ with [C# 15+](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15), prefer a native `union` for a fixed set of alternatives with different data. Give each case a distinct type carrying only its valid data. For example, in `union Decision(Approved, Rejected);`, approval carries a reference and rejection carries a reason. Use an enum for simple labels.

Choose a `closed` class or record when the cases belong to a common base with shared state or behaviour. Its direct subclasses must be in the same assembly. Close intermediate types too when matching exhaustively on their descendants.

Handle each case explicitly in `switch` expressions so a new case triggers a compiler diagnostic. Check default construction and deserialisation. A [default union](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/union) can contain `null` even with non-nullable cases.

## Validated value objects
- **Basic validation**: implement in `init` body of the property (not just constructor) to also catch `with`-expression mutations. Validate in convenience constructor's property assignment.
- Use `[SetsRequiredMembers]` only when the constructor assigns every required member through its normal validation path. The compiler trusts the attribute.
- For cross-property invariants such as a date range, use a class with a constructor or factory that validates the complete new state. `with` copies first, then applies assignments individually, so `init` can see old and new values together. Implement value equality where needed.
- **Never `struct`** for validated VOs: `record struct` allows zeroed-out default instances that bypass all validation.

**Enum switches.** Keep missing named case inspections at Warning (e.g., Roslyn IDE0072). When adding an enum member, check existing switches for fall-through to a catch-all arm.

**Runtime type instantiation.** Avoid enum switches that duplicate the subtype list. Use `Activator.CreateInstance()` where viable with uniform constructors.
