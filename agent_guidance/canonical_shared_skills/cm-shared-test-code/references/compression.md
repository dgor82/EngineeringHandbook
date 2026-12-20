# Test compression

What failure can this test catch that the others would miss? Remove exact duplicates and checks guaranteed by the type system or language. Keep assertions about application behaviour. For example, if a rejected operation must leave state unchanged, assert that state explicitly. The operation could mutate it before throwing.

Check for cases inherited by multiple concrete test classes. Keep cases that exercise distinct contracts or configurations. Keep a lifecycle or integration test when combining the steps can expose a failure that testing each transition alone would miss.

Distinct cases can repeat costly setup. Before merging or removing them, check whether a [smaller execution boundary](boundaries.md#execution-cost-and-test-boundaries) would preserve each case at lower cost.

Merge tests that share identical setup but assert different properties of the same outcome. Use `[Theory]` with `MemberData` when the same assertion applies across a set of inputs that vary only in data.

Before removing a weak test, name a plausible production edit that would break the promised behaviour. If this is its only coverage, strengthen the assertion or exercise it at a better boundary. Keep the decisive action and expected result visible when extracting helpers.
