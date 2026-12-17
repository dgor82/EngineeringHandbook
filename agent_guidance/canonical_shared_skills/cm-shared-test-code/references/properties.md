# Examples and properties

Start with a rule that should hold throughout a defined domain. Derive expected results from an independent source such as an agreed decision table. Try a plausible wrong implementation against the assertions. Would they detect an empty result, a constant answer or a skipped action?

For a small set of decisions, enumerate the meaningful combinations in a parameterised unit test. Include both directions of an eligibility rule, equality at a threshold and conflicting conditions where precedence matters. For example, a used, expired voucher may need a different rejection from an unused, expired one.

Use property-based testing when the space is hard to enumerate and one independent assertion can distinguish correct from incorrect outcomes across many cases.

- Generate representative values, including boundaries, duplicates and awkward combinations. Construct valid inputs directly and exercise invalid inputs deliberately. Check which cases the generator actually reaches. A condition that rarely holds can make a test pass almost without exercising the rule.
- For a workflow, generate actions from a known starting state. Check invariants after each step and observable effects against a simple model. For example, after adding, editing and removing items, a selection must refer to an existing item or be empty. Also check when a selection must survive, or always clearing it would pass.
- Shrink failures to a small reproducing case while preserving the relevant preconditions. Retain enough information to replay it and keep a focused regression example when it clarifies the rule.

Generated examples sample the domain. Exhaustive enumeration covers only the cases represented in the table. Use a controlled integration check for guarantees that depend on real transactions, scheduling or delivery. For example, a sequential test of a voucher's state cannot establish that two concurrent requests issue only one credit.
