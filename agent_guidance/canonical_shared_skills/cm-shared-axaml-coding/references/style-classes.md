# Style classes

**Style classes over inline properties** — keep AXAML uncluttered by extracting repeated property setters into named style classes:
1. Reuse an existing style class if it fits.
2. If nothing fits, define a local class in the view's `<ReactiveUserControl.Styles>` block (or equivalent).
3. Promote a local class once multiple views need the same visual role.

Use descendant selectors (e.g. `Button.nav-button PathIcon`) to style child elements from a parent class, avoiding separate class declarations for every nested control type.

For a layout setter that should reach only one level, use `>` to match direct logical children. For example, `ScrollViewer.results-list > ItemsControl` scopes an inset to the outer list's content and leaves lists in its rows alone. Check the logical tree when a wrapper or template changes where the control is attached. [Avalonia selector syntax](https://docs.avaloniaui.net/docs/styling/style-selector-syntax#child-operator)

**Verify every class literal against a declared selector before using it.** Avalonia accepts arbitrary names in
`Classes="..."`; compiled AXAML can therefore build successfully even when no matching style exists, while ReSharper
reports `Xaml.StyleClassNotFound` and the control renders without the intended styling. For every class newly added to a
view, search the view's local styles and its included design-system class file for a selector matching both the control
type and class (for example, `Classes="section-heading"` on a `TextBlock` requires
`TextBlock.section-heading`). Do not infer class names from a design system, another UI framework, or a visually similar
token. If the class is absent, use an existing declared class, define a local class, or use the established explicit
properties for a one-off element. A successful build does not replace this check.
