# Selection and navigation

**Selection state in `ItemsControl` templates** — compiled bindings inside `DataTemplate` can't compare "is this item the selected one" via the parent VM. Put a `[Reactive] IsSelected` property on the item class (extend `ReactiveObject`), and have the parent VM update all items when selection changes. Bind visuals to `IsSelected` directly.

**DataGrid multi-selection.** Use row selection as the source of truth.

- Set `SelectionMode="Extended"` and bind each row checkbox two-way to the owning row container: `IsChecked="{Binding $parent[DataGridRow].IsSelected, Mode=TwoWay}"`. `DataGridRow.IsSelected` is the selection source of truth; binding a separate row-VM `IsSelected` or manually rebuilding `SelectedItems` from `PointerPressed` races the DataGrid's own pointer processing and led to dispatcher-post workarounds.
- Avalonia `DataGrid.SelectedItems` is not a bindable property. Subscribe to `SelectionChanged` in activation-scoped code-behind, copy `grid.SelectedItems.OfType<TRow>().ToList()` to the ViewModel, and derive the select-all checkbox from that same selection as `false` / `true` / `null` for none / all / some. Dispose the subscription with the view activation.
- Implement select-all as a full-size transparent `Grid` in the template-column header with `PointerPressed`; make the visual three-state checkbox `IsHitTestVisible="False"` and set `e.Handled = true`. Do not wrap it in a `Button`: the button's own template, content layout, and click/selection handling caused alignment and interaction conflicts.

Size the select-all glyph against the actual header and cell templates. Clear stale selection when a reused view receives a different item set.

**Preserve state on "Change" re-entry** — when the user taps "Change" to re-enter a selection screen, restore the current selection on entry. Pass it at construction for a transient screen or load it on the existing instance for a reused screen.
