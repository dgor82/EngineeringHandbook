# Architecture and domain boundaries

- System organisation (e.g., DI, clean architecture, SOLID) → OOP
- Implementation detail (e.g., data transforms, pipelines, pattern matching) → FP

- **DDD** with ubiquitous language
- **Composition over inheritance**: use interfaces for polymorphism (avoid default implementations); compose for DRY. Pragmatic exceptions for lower-level code or flat hierarchies or abstract entities (domain model). Sub-typing should not be conflated with implementation sharing.
- **Vertical slicing**: deliver small, incremental functionality spanning all architectural layers for quicker iterations and feedback loops
- **Depth over shortness**: prefer John Ousterhout's "depth" framework (complexity hidden / interface complexity) over "shorter is always better". Deeper functions and classes hide more complexity behind simple interfaces and are more useful for design.
- **Visibility**: domain types public (cross-layer contracts); infrastructure types internal (accessed through interfaces)
- **Push variation to the edges**: keep core types stable and unconditional; move branching, configuration, and polymorphic dispatch to the boundary/composition layer.
- **Deterministic behaviour**: prefer replayable, traceable systems with explicit state transitions. Avoid hidden side effects; surface costs and transitions so behaviour is easy to reason about.
