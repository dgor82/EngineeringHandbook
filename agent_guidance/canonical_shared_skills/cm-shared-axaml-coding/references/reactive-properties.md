# Reactive properties

**`ImmutableArray<T>` must always be initialized** — `ImmutableArray<T>` is a value type whose `default` is uninitialized (not `Empty`). Accessing `.Length` on a `default` value throws `NullReferenceException`. Always initialize `[Reactive]` properties, record fields, and constructor parameters with `ImmutableArray<T>.Empty`.

**Use `[Reactive]` for visibility-bound properties** — AXAML `IsVisible="{Binding Prop}"` and `!Prop` negation only work if the property raises `PropertyChanged`. Computed properties (`=> expression`) do not. Use `[Reactive]` properties and set them explicitly when state changes.

**UI thread.** A ReactiveCommand schedules its own results and execution notifications. Property writes inside its task body still run on the continuation’s thread. After an await that can resume on a worker, marshal UI-bound updates to the UI scheduler or Avalonia dispatcher.
