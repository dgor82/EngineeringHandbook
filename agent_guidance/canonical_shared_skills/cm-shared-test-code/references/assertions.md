# Assertions and equivalence

- Assertions must verify exactly what the test name claims. If the test says "expired coupon is rejected at checkout", assert that the coupon was rejected — not just that some method was called.

- Use xUnit `Assert.Equivalent()` for recursive comparisons of public fields and properties. Unwrap values held behind non-public members and assert the state that matters.
- Await asynchronous assertions so their failures reach the test runner.
- If entities implement equality by ID, two instances with different state can compare equal. Assert the fields that prove the named behavior.

Use an expected value derived independently from the contract or source. For example, spell out the expected topic name in a test for a published topic, so renaming the production constant breaks the test. For a negative assertion, establish that the input loaded and exercise the operation that could have produced the effect. For example, to check that cancellation prevents charges, cancel a subscription that could otherwise incur a charge, run billing and inspect the charges.

Assert exact facts even when the producer is variable. For free-form output, check its structure exactly and evaluate the required meaning separately with an explicit criterion. Check that tolerances exclude the failure the user cares about.
