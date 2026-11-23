# Cross-cutting behaviour

- **Minimal AOP**: stick mostly to specific, local implementations for cross-cutting concerns (logging, error handling, validation) unless there is an overwhelming case for AOP. But never dynamic interception or compile-time weaving.
