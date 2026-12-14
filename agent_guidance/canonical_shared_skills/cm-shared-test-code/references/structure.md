# Test structure

- Tests are not exempt from the no-duplication rule. Extract repeated setup, assertions, and transformations into well-named helpers (e.g., `GivenExpiredCoupon()`, `AssertOrderTotalEquals()`). This removes repetition and makes the test read as a clear narrative of intent rather than a wall of mechanics.

- Use `var` — avoid explicit variable types unless needed for clarity.
- Use class fields for variables reused between tests.
- Use nested inner classes (inheriting from the parent) to group related tests by topic — this gives IDE test explorer grouping and inter-group parallelism. Shared fields, constructors, helpers, and static members stay in the parent class.
- Order test class members: fields, constructor, helpers/disposal, then test methods. Helpers form a test-class-specific DSL — placing them before tests lets readers understand the vocabulary before encountering the test cases.
- Use literals for clear one-off values and name values whose purpose needs explaining.

- Use `static using` directives to reduce ceremony.
