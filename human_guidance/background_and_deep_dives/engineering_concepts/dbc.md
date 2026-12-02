# Design by Contract and Error Handling

## The True Meaning of Design by Contract

We use Design by Contract (DbC) principles, and avoid common misconceptions about how responsibilities are distributed. The proper understanding involves a clear division of responsibilities:
- **Caller's Duty**: Follow the contract by providing valid inputs that meet preconditions
- **Callee's Duty**: Enforce the contract by validating inputs and failing fast when preconditions aren't met

This means validation logic belongs in the method being called, not just in calling code. This approach differs from what some educators mistakenly teach as DbC, where clients must check conditions before calling methods.

It's crucial to distinguish between two fundamentally different types of failure:

1. **Programming Errors**: Contract violations that indicate bugs in the code itself. These should fail fast with clear exceptions.

2. **Expected Runtime Failures**: Errors like network issues or invalid user input that well-written software must handle gracefully.

DbC focuses primarily on the first category, providing mechanisms to detect programming errors early rather than letting them propagate and manifest in confusing ways. The second category is addressed through normal error handling mechanisms like try/catch blocks.

## Avoiding Defensive Programming

A common misconception is equating Design by Contract with Defensive Programming. In reality, they represent almost opposite approaches:

- **Design by Contract**: Fails fast and visibly when contracts are violated, making problems immediately obvious
- **Defensive Programming**: Attempts to "work around" invalid inputs, potentially hiding issues and making debugging much harder

Explicitly avoid defensive programming except in specific security contexts (like sanitizing user inputs to prevent injection attacks). Validate untrusted input at the system boundary. Within the system, fail fast on contract violations to prevent cascading failures that are harder to diagnose.
