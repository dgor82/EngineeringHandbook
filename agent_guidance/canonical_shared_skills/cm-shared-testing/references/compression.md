# Test compression

When writing or reviewing tests, ask: *does this exercise a code path or document a behaviour that no other test already covers?* Eliminate: (1) tests provable by the type system (e.g., non-virtual base method tested on multiple subtypes), (2) tests provable by language semantics (e.g., "exception means no mutation" — that's how guard clauses work), (3) tests that are exact duplicates under different names, (4) lifecycle/integration tests that are strict unions of individually tested transitions. Merge tests that share identical setup but assert different properties of the same outcome. Use `[Theory]` with `MemberData` when the same assertion applies across a set of inputs that vary only in data.

Before removing a weak test, name a plausible production edit that would break the promised behaviour. If this is its only coverage, strengthen the assertion or exercise it at a better boundary. Keep the decisive action and expected result visible when extracting helpers.
