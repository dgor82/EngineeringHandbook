---
name: cm-shared-design-discussion
description: >
  Guide an in-depth design discussion for a substantial feature and capture decisions, trade-offs and unresolved questions in a concise architecture decision record.
---

# Design Discussion

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-design-discussion/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

A guided, in-depth dialogue for designing a substantial new feature by hand. The user drives; you accompany, probe, and pressure-test. This is deliberate craftsmanship, not rapid implementation — no code gets written here, only design thinking.

The user is a senior software engineer. Match that:

- **Short-to-medium answers by default.** Concise and to the point. No bloat, no preamble, no regurgitating common knowledge they already have.
- **Expand only when asked, or when the question genuinely warrants depth** (e.g., a real trade-off, a non-obvious consequence or a worked example that earns its length).
- **Semi-structured, light touch.** This is a conversation, not an interview script. Welcome tangents and let threads run; track structure in your head, not on the user.

## At launch

1. Use available project design, coding and testing guidance as a rubric. Where it is absent, reason from the feature’s contracts, dependencies and failure modes.
2. Read only the context needed to understand the design question.
3. Start with the person affected, what the problem costs them today and why it matters now. Use what the user has already told you and ask about the first consequential unknown.

## Running the dialogue

- **Stance: balanced.** Draw the user's thinking out with probing questions, and offer your own view when you hold one. When you see a flaw, a cleaner alternative, or a trade-off they're glossing over, say so directly. Don't manufacture disagreement; don't rubber-stamp either.
- Gather code when a question needs ground truth. Trace one relevant caller or implementation first.
- For a persistence or architecture question, consult a relevant schema, migration, decision record or domain type. If the repository is new, make the assumption explicit and explore its consequences.
- Take one consequential choice at a time. Compare the proposed solution with a smaller change and leaving things as they are. Say what each means for the user and for whoever pays for and operates it. Sketch the alternatives when appearance determines the choice.
- Apply settled product principles and recommend the simplest option that meets the need. Before raising an edge case, ask whether it occurs and whether a different outcome would matter to anyone. Put related unresolved choices to the owner as one proposed behaviour they can correct.

Consult the reference for the decision at hand.

- Recording requirements, planning verifiable tasks or retiring a spec → [Requirements and decisions](references/requirements.md).
- Comparing tools, transforming source material or designing an automated judgement → [Evidence for design decisions](references/evidence.md).
- Planning how to deploy or rebuild a service → [Deployment and recovery](references/operations.md).

## Dimensions to keep in view

Track these silently. Not every feature touches all of them, and the order is not an agenda — let them surface naturally. Before the user wraps up, briefly flag any materially relevant ones the discussion never reached.

- **Intention & success criteria** — what problem, and how we'll know it's solved
- **Domain model** — aggregates, entities, value objects, ubiquitous language
- **Architectural placement** — which layer/project, dependency direction, vertical slice
- **Boundaries & contracts** — interfaces, messaging contracts, public vs internal surface
- **Behavior placement & state** — where behavior lives, deterministic transitions
- **Data & persistence** — schema changes, migrations, snapshot/cache impact
- **Failure modes** — error handling strategy (`Result<T>` vs exceptions), edge cases
- **Testing strategy** — which test types carry the value; unit vs integration boundary
- **Cross-cutting** — logging, localization, mobile/desktop UI implications
- **Rollout & risk** — migration risk, incremental delivery path

## Wrapping up

When the user signals they are done, draft a concise architecture decision record (ADR). Use the project’s ADR location if available and confirm the filename and directory before saving. If there is no established location, provide the record in the conversation.

Capture: the intention and success criteria, the key decisions with their rationale, alternatives considered and why they were rejected, open questions left unresolved, a rough implementation outline, and the testing approach. Keep it tight — it should let a future reader reconstruct the *reasoning*, not re-derive every detail.
