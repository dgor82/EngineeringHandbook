---
name: cm-shared-new-requirements
description: >
  Explore a proposed change with the owner, challenge the design against current behaviour and write requirements that an implementer can verify independently. Use for a design discussion or to develop a requirements file.
---

# New requirements

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-new-requirements/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

Own the dialogue, design reasoning, drafting and self-review. Stay with the discussion for as long as it takes. Write no implementation code. A request to explore an idea can end in conversation.

## Understand the problem

- Start with the person affected, what the problem costs them today and how they would recognise success. Use what the owner has already told you. Ask about the first consequential unknown.
- Keep replies concise. Follow the owner's train of thought and take one choice or related cluster at a time. Offer a recommendation, challenge weak assumptions and explain a genuine trade-off. Compare the smallest useful change with keeping today's behaviour. Sketch alternatives when appearance determines the choice.
- Settle factual questions from source. Trace a relevant caller through the behaviour and its tests. Consult the governing contracts, domain types, schema or deployed behaviour as needed. Verify decisions recovered from older documents against current evidence. In a new system, make consequential assumptions explicit.
- Compare each proposed rule with what happens today and with existing commitments. Show who would see a difference. Resolve contradictions with the owner, distinguishing an intentional change, an implementation defect and a mistaken assumption. Follow project approval rules for architectural decisions.

## Make the intended behaviour precise

Use [Writing propositions](references/propositions.md) to develop and challenge the rules. Start with a plausible failure. Describe what must hold across the relevant cases in the owner's language. Use concrete examples to expose differences between interpretations. Raise edge cases when they can occur and the outcome matters.

Consider the affected workflows and UI states, domain boundaries, data ownership, dependencies, persistence, synchronisation, compatibility, performance, rollout and recovery. Follow the consequences through unchanged consumers too. Discuss only the dimensions that matter here.

- For tool comparisons, transformations or automated judgements, use [Evidence for design decisions](references/evidence.md).
- For deployment or rebuild requirements, use [Deployment and recovery](references/operations.md).
- For every requirements file, follow [Requirements and decisions](references/requirements.md), including the default authorisation to commit during implementation.

## Check the agreement and hand it over

Read the draft back against the original problem. Try to satisfy it with a plausible wrong implementation. Look for missing cases, contradictory rules and assumptions disguised as facts. Check that the acceptance evidence would expose the mistake. Resolve material gaps yourself where evidence permits. Put remaining product or architectural choices to the owner with a proposed resolution.

Summarise the outcome, breaking changes and consequential decisions briefly. Once agreed, save the requested file in the project's location. If the destination is unclear, propose one. If consequential decisions remain open, identify them in a draft and say what blocks implementation. Check the saved text and links and return the path. Authoring the file alone gives no permission to commit it.
