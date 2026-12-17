
# Style-Guide: Engineering & Team-Work Practices

- [Style-Guide: Engineering \& Team-Work Practices](#style-guide-engineering--team-work-practices)
  - [Vertical Slicing](#vertical-slicing)
  - [Domain-Driven Design (DDD)](#domain-driven-design-ddd)
  - [Comments](#comments)
  - [Continuous Refactoring \& Simple Design](#continuous-refactoring--simple-design)
  - [Design Decisions](#design-decisions)
  - [Code Review](#code-review)
  - [CI/CD](#cicd)

 
## Vertical Slicing

The motivation for adopting Vertical Slicing is to ensure that any development efforts are focused on delivering small, incremental pieces of functionality that span all the architectural layers from the UI to the backend and/or all components and platforms. This translates to quicker iterations and feedback loops, which in turn guarantees tighter alignment of development with user feedback and  requirements.

## Domain-Driven Design (DDD)
(replaces 'Metaphor' from XP)

DDD emphasises a deep understanding of the domain to inform our software design. The central concept here is developing a 'ubiquitous language' which domain experts and coders share. This language is reflected in the naming and choice of abstractions in the code, making it partially comprehensible to non-technical stakeholders. Where a project would benefit, this can lead to an internal Domain-Specific Language (DSL). DDD ensures our code stays closely aligned with business needs and the real-world subtleties of the domain. It also facilitates a common language and thus improved communication with non-technical domain experts.

## Comments

The code is the primary source of project documentation (with documentation related to DevOps and architecture a possible exception). We avoid explanatory comments inside the code-base. In most cases when feeling the need to add a comment, it turns out there was an underlying naming or design issue. See Uncle Bob vs. Prof. John Ousterhout in this [epic debate](https://github.com/johnousterhout/aposd-vs-clean-code/blob/main/README.md?utm_source=substack&utm_medium=email). 

However, there are important exceptions:
- At the point a constraint applies, record a non-obvious intent, the alternative that would violate it, or the external contract that governs it (e.g. in config-related code).
- Explanatory `XML doc comments` on deep *public* methods (and even more important on *published* methods, see distinction in [Fowler](https://martinfowler.com/ieeeSoftware/published.pdf)) i.e. those that are non-obvious and hide a good amount of complexity. We usually stick to the `summary` tag: in most cases it's redundant to specify the `params` or `return` values, they are already visible in the signature.

## Continuous Refactoring & Simple Design

As described in great detail by authors like Robert C. Martin (Uncle Bob), Martin Fowler, Kent Beck etc.

Extract exact duplication when it appears twice. For similar implementations with meaningful differences, wait for three examples before designing a common abstraction. Fix nearby design problems when the scope and regression risk are manageable. Record riskier follow-up work as technical debt.

See [test brittleness and evolution](../background_and_deep_dives/engineering_concepts/testing_tradeoffs.md#test-brittleness-and-evolution) for how test design affects the cost of refactoring.

## Design Decisions

Start substantial feature designs with the problem and how to tell whether it is solved. Trace the affected code and data to check assumptions. Work through the relevant contracts, failure paths, tests and rollout risks. Capture the agreed behaviour and its acceptance criteria in a requirements file. Use a short architecture decision record for choices with lasting implications across features. Explain the context, alternatives and consequences.

For a proposed feature, compare the smallest useful change with keeping the current behaviour. Describe the cost of the problem today and who gains or gives something up under each option. A sketch can settle a choice about appearance. An edge case needs a product decision when it can occur and the outcome matters to someone.

Keep an owner's governing principle with the requirements it spans. Distinguish settled decisions from assumptions and recommendations. Resolve conflicts with existing behaviour explicitly, including who will experience a breaking change. Agree how to observe success. For example, an export that opens as CSV demonstrates one requirement. Selecting a table and checking its exported rows demonstrates another.

For each business rule, identify the cases it covers, the conditions and the guarantee. Ask which wrong answer would still satisfy it. For example, requiring every returned record to match a search admits an empty result. Requiring every matching record to appear admits an unfiltered result. Together, the two rules determine membership. Decide separately whether duplicates, order and pagination matter.

Use types to rule out invalid states where practical. For a workflow, check the initial and restored states and how each transition preserves the invariants. Try actions in sequence, including failures and retries. A rule that holds after each sequential update may still fail when two writers read the same original state. See [examples and properties](testing.md#examples-and-properties).

When comparing tools, use the customer's workload and representative settings. Report hardware, startup cost, measurement method, service calls, support lifetime and recurring costs. For a transformation, check the meaning of the result at its destination, including units, source identity and uncertainties in the original. For a score that controls a product action, define the evidence and consequence up front. Calibrate the threshold on independently labelled examples according to the cost of each kind of error. Keep blocking outcomes visible individually.

## Code Review

Start with the requirements file or the original request and any agreed changes. Trace each promised outcome to the implementation and its evidence. An omitted requirement can leave no trace in the diff. Read the diff alongside its callers, contracts and dependency registrations. Check affected failure paths and what the tests actually prove, including behaviour whose tests are missing from the diff. Give each finding a location, a concrete consequence and a suggested correction. State any relevant scope you could not verify.

## CI/CD

Follow each repository's CI/CD workflow. See the [continuous integration background](../background_and_deep_dives/mentorship_distillation.md#continuous-integration-historical-context-and-nuance).

Verify the promised outcomes on the version and at the destination the owner requested. For a shared release, agree which commits belong in it and share verification of the combined revision. Record what an urgent release has and has yet to establish, who accepted the risk, and who will finish the checks. Put a handoff in the active task record with remaining changes, dependencies, decisions and evidence for the next engineer.

Keep the application's deployment procedure with its code. A rebuild needs the versioned service configurations, their ports, the ordered setup steps, and a live check of the served result. Keep an off-host recovery source for unique data and secrets. Caches can be regenerated. Before moving work to another machine, check whether serving the user would now depend on both hosts.
