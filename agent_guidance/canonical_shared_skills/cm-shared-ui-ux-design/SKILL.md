---
name: cm-shared-ui-ux-design
description: >
  Design or review mobile and desktop screens, dialogs and interactions. Use for hierarchy, visual states, action feedback, component selection, density, accessibility and platform affordances.
---

# UI/UX Design Language

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-ui-ux-design/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

Use a documented design system when available. Read the rules for the affected components and inspect one working example. If there is no guide, inspect adjacent screens for established components and tokens. On a first screen, start with native controls, a small consistent spacing and type scale, and the states below.

Before designing a screen or recovery path, consider why the person is here, what they might lose and what they need to know on returning. If explaining a state is difficult, first see whether the system can prevent it. Match the operation’s reliability to the consequence of losing it.

## Screen design

1. **Hierarchy and rhythm.** Lead from title to section to detail. Use tighter spacing within related content and larger gaps between groups.
2. **Empty states.** Explain what an empty list means and offer the next action when one exists. Distinguish “no items yet” from “no search results.”
3. **Loading and progress.** Give input an immediate visible response, before starting work that depends on the network or grows with the data. Check on a representative workload that the feedback renders in time to prevent an accidental second tap. For example, an action button can show a busy state while an initial list load can use a progress indicator.
4. **Glanceable status.** Combine colour with a label, shape or position. Keep the meaning of each status colour consistent.
5. **Action hierarchy.** Give the highest-priority action the strongest emphasis. Make navigation rows and tappable cards recognisable, and give destructive actions an appropriate confirmation.
6. **Motion.** Use brief transitions to explain a change, such as a chevron rotating as details expand. Respect platform motion preferences.
7. **Progressive disclosure.** Show a useful summary first, then provide a path to details. For example, a master-detail pane can keep list context visible.
8. **Feedback.** Confirm the outcome of an action. Keep validation beside the field, show a recoverable error where the user can act, and keep success feedback brief.
9. **Icons.** Use a consistent icon vocabulary and pair unfamiliar symbols with words. Give icon-only controls an accessible name and desktop tooltips.

## Applying a visual system

Choose spacing, radii, typography and icon sizes by role. Reuse components that already express the required interaction. Use surfaces, spacing and edges to group content. Reserve prominent accents for priority actions, and use restrained status treatments such as a labelled row with a coloured edge. Carry selected, focused, hovered, pressed and disabled states through any custom styling.

Walk through the affected flow before presenting it for review. Read the complete messages aloud with their labels, counts and surrounding text. Check uncertain wording and gestures against the platform’s guidance and comparable screens. A recovery message should say what happened to the person's work and whether they need to act.

Update the design-system rule alongside changes to a shared component's contract. Keep blocking notices visible until the condition clears.

## Platform differences

Pick density per surface by what the surface is *for*:

- **Task / monitoring / detail surfaces** (e.g., dashboards, item details and guided wizards) lean mobile-like even on desktop: grouped cards, generous space, one obvious primary action, drill-in.
- **Bulk-administration surfaces** (e.g., setup tables, rosters and large data lists) legitimately stay dense and table-first on desktop — that density *is* the right design for high-volume admin work, not a shortcut.

Both dense tables and spacious cards need useful empty states, progress, status and feedback.

### Desktop-native affordances (first-class)

- **Hover feedback** on every interactive element — the desktop analogue of mobile's pressed state.
- **Right-click context menus** for row/item actions, so common operations don't force a select-then-click-a-separate-button two-step.
- **Keyboard navigation and shortcuts** such as a logical Tab order, Enter to open or confirm, Esc to dismiss and arrow-key list traversal.
- **Tooltips** for icon-only controls and truncated or abbreviated data.
- **Master-detail panes** — a persistent list + detail pane is the desktop-native equivalent of mobile's full-screen drill-in; prefer inline detail panels and inline editors over a modal window per edit where the action is non-destructive.
- **Resizable / sortable columns** and compact pointer targets, since a pointer is precise.

### Translating touch interactions

For example, a mobile bottom sheet can become an anchored picker, inline panel or blocking desktop dialog. Put a floating add action in a visible desktop toolbar, and offer refresh through a command or live updates. Size hit areas for the input device. Preserve the action’s purpose when choosing its platform-specific form.
