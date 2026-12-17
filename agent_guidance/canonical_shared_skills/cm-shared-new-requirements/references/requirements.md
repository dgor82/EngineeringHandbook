# Requirements and decisions

Write for an implementer starting a fresh conversation. Include only what helps decide whether a proposed solution is acceptable.

- **Purpose and scope.** Who needs what outcome? Describe the current behaviour that matters, what changes, what must survive and what is outside scope.
- **Rules and examples.** Define terms where interpretations differ. State the [propositions](propositions.md) and include examples and counterexamples that settle difficult cases. A decision table or state diagram can express interacting rules more clearly than prose.
- **Decisions and constraints.** Distinguish agreed choices from recommendations and assumptions. Explain the decisive trade-off. Include compatibility, migration order, recovery and measurable limits where they constrain delivery. Link to authoritative sources and approved designs. Leave implementation choices open wherever the outcome permits variation.
- **Acceptance evidence.** Describe what an observer must be able to establish and where. For example, parsing an export establishes its format. Selecting a table in the UI and checking the exported rows establishes which data the customer receives. Leave test selection, review timing, work sequence and commit boundaries to the implementer and repository guidance.

Unless the owner specifies otherwise, include this authorisation in every new requirements file:

> When asked to implement these requirements, you are authorised to stage and commit the changes needed to deliver them. Keep unrelated changes out of those commits.

Keep a governing principle in the owner's terms and put it where every affected feature draws its requirements. For a decision with lasting architectural consequences, use the project's architecture decision record (ADR) convention. Record the context, choice, credible alternatives and consequences there and link to it.

During authoring and implementation, resolve discrepancies at the earliest affected rule and check its dependants. Keep the agreed requirements separate from progress updates, verification logs and review or remediation history. After delivery, preserve the file as a historical record. Maintain enduring contracts, rationale and operating instructions in their usual homes as the system evolves.
