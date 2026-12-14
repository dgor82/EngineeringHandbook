# Test boundaries and coverage

- Functional-Unit (pure functions, no mocking)
- Component-Unit (mock DB/external only, classic school)
- Use-Case (mock external boundaries)
- Targeted-Integration (real DB or real API, not both)
- System-Integration (real everything except UI).
- Additional types:
  - Verification/Exploration-Unit (verify assumptions or learn 3rd-party APIs)
  - Acceptance Tests (use-case tests, system integration tests and manual click-throughs as needed).

Default to unit tests for business rules and use cases. Use an integration test when the relevant behavior belongs to the real dependency, such as a database constraint or a query. For database behavior, use the production database engine in an isolated instance, for example through Testcontainers.

Prioritise edge cases, error conditions, boundary values, broken assumptions, invalid inputs and graceful degradation. Judge coverage by the behaviours the assertions distinguish. No test-coverage tools.

- **Test through the existing public API. Never modify production code solely to make it testable** — do not add `public` modifiers, create test-only interfaces, expose internals, or restructure production code just to accommodate a test. However, difficulty testing *is* a legitimate signal of a design smell in production code. The litmus test: would you make this change even if no test existed? If yes, it's a design improvement. For example, you might extract a class with genuine responsibility, split a god method or introduce a meaningful interface. If no, it's test-driven pollution — rethink the test approach instead.

- Thin adapter classes wrapping external libraries, such as device sensor APIs or push notification SDKs, are not worth unit-testing. Extract conditional logic into pure, testable services instead.
- Keep tests in the established test stack. Exercise real dependencies when their behavior is what the integration test verifies.

For an integration check, name the property the user or owner depends on and measure it at the nearest boundary that can establish it. For example, parse the exported file and inspect its contents. To check application wiring, invoke the installed entry point with representative arguments and inherited environment. Use a narrow seam for unavoidable process-wide effects.
