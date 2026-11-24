---
name: cm-shared-axaml-coding
description: >
  Conventions and pitfalls for writing or modifying Avalonia client UI — AXAML views, styles and style classes, value converters, DataTemplates, and ViewModels that produce user-facing (translated) strings. Invoke whenever creating or editing any `.axaml` file, a converter, a style/class file, or a ViewModel property bound to the UI. Trigger when the user asks to build a screen, card, list, dialog, or control; tweak layout, styling, colors, icons, or scrolling; wire up tap/command handling; or add/translate display strings.
---

# AXAML & Client UI Coding

From the consuming repository root, open `.agents/project-specific-shared-skill-refs/cm-shared-axaml-coding/INDEX.md` if present. Follow the entries relevant to the task, resolving their links from the index directory. Bundled references below are relative to this skill.

## Implementing a view

- Reuse the project's components and tokens for their documented roles. In a new project, start with the active theme and view-local styles.
- Identify which control or ViewModel owns each change of state and which control handles each gesture. For example, a checkbox reflecting grid selection should bind to the grid's row selection. A second selection flag can fall out of sync when the user selects a row with the keyboard.
- Expose translated text for display and a stable, typed key for any state that drives an icon, colour or template. Changing language should preserve the meaning of those visuals.
- Check the result in the affected host and state. A style can compile even when its selector matches nothing. For a change that should update a visible screen, exercise the transition with the screen open.

Check syntax against the installed Avalonia version. If the avalonia-docs MCP server is available, consult its expert rules and API lookup. Otherwise use the installed API, a nearby working view or the framework documentation.

## Guidance by change

Read each reference that matches the control, binding or interaction you are changing. A single edit can affect both sides of a binding or gesture.

- Adding or reusing a style class or scoping a selector → [Style classes](references/style-classes.md).
- Changing a brush, resource scope, host density, Fluent control state or template override → [Themes, resources and control templates](references/themes.md).
- Adding translated copy, plural forms or live language switching → [Localisation](references/localisation.md).
- Exposing display values, selecting presentation keys or binding a converter → [ViewModels and converters](references/viewmodel-bindings.md).
- Changing visibility notifications, reactive collections or UI-bound state after an await → [Reactive properties](references/reactive-properties.md).
- Changing repeated row layouts, text trimming, template selection or a two-state card → [Row templates and card layouts](references/row-templates.md).
- Changing item selection, DataGrid multi-selection or restoring selection on re-entry → [Selection and navigation](references/selection.md).
- Binding row commands, reconciling taps with pan or zoom, or changing a pointer hit target → [Commands and pointer gestures](references/commands-and-gestures.md).
- Opening or dismissing a mounted overlay or controlling hit testing when closed → [Overlays](references/overlays.md).
- Changing scrollbar spacing, scrolling a virtualised list to the top or handling a refresh gesture → [Scrolling and pull-to-refresh](references/scrolling.md).
