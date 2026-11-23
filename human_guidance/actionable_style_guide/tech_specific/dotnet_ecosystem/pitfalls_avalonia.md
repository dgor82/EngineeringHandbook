# Avalonia Pitfalls

See [Avalonia and reactive MVVM](../../../background_and_deep_dives/dotnet_ecosystem/avalonia_ui.md) for the background on resource scope, layout, and reactive state.

- [Shared styles and icons missing on one platform](#shared-styles-and-icons-missing-on-one-platform)
- [A grey flash on custom button hover](#a-grey-flash-on-custom-button-hover)
- [Converter colours stuck in the previous theme](#converter-colours-stuck-in-the-previous-theme)
- [Overlay scrollbar clips row content](#overlay-scrollbar-clips-row-content)
- [Hidden layouts make virtualised rows expensive](#hidden-layouts-make-virtualised-rows-expensive)
- [Translated rows keep the previous language](#translated-rows-keep-the-previous-language)
- [A ViewModel update reaches controls on a worker thread](#a-viewmodel-update-reaches-controls-on-a-worker-thread)
- [Row checkboxes fight DataGrid selection](#row-checkboxes-fight-datagrid-selection)
- [A tap target interferes with panning](#a-tap-target-interferes-with-panning)
- [Pull-to-refresh intercepts row taps](#pull-to-refresh-intercepts-row-taps)

## Shared styles and icons missing on one platform

A shared view can render with missing styles or icons if it references classes or resources loaded by only one application host. For example, CheckMade's submission wizard lost its banner styling and icon on desktop because the mobile host alone supplied them.

**Prevention.** Check that the selector matches the control type and is in scope wherever the view runs. Verify that referenced resource keys resolve in each host. [CheckMade banner fix](https://github.com/CheckMadeLtd/CheckMade/commit/6005ba01ae6c2a45d35c2a5dad758b0a588234d0) (no public access)

## A grey flash on custom button hover

A button with a custom hover fill can briefly show Fluent's default grey when the pointer enters. The template's content presenter can still paint or animate its default background.

**Prevention.** Set the template content presenter's base background explicitly, typically to `Transparent`. Set its hover and pressed backgrounds for the custom state and omit the presenter's `BrushTransition`. [CheckMade hover fix](https://github.com/CheckMadeLtd/CheckMade/commit/1981980aa4e3fd138a2bdf3f2bc810a4ccd9d64a) (no public access)

## Converter colours stuck in the previous theme

A converter that copies a resolved theme colour into a new brush can leave an open view displaying the previous theme's colour.

**Prevention.** Return the shared theme-reactive brush for the intended role. Give alternate treatments their own themed resources. Test by switching the theme with the view still open. [CheckMade theme-switch fix and test](https://github.com/CheckMadeLtd/CheckMade/commit/d99e4b4013c83bb8e3f0d652cd4430dd971f3022) (no public access)

## Overlay scrollbar clips row content

An overlay scrollbar can cover the trailing content of a narrow row. In affected versions or templates, padding on the scroll presenter can clip the viewport while the row still measures at full width. This covered trailing figures in CheckMade's dashboard.

**Prevention.** Check the active scroll template and test with long labels at the narrowest supported width. When the presenter clips without narrowing the row, put the trailing inset on the direct content child. Give the label the remaining finite width so `CharacterEllipsis` can take effect. [CheckMade scrollbar fix](https://github.com/CheckMadeLtd/CheckMade/commit/d7fc7a33ad077b10955f25b42817c64c76c07d5f) (no public access)

## Hidden layouts make virtualised rows expensive

If each realised row contains several layouts toggled with `IsVisible`, all those controls are constructed and bound. Virtualisation limits how many rows have controls, so the cost of each hidden layout still matters.

**Prevention.** Select the layout with a deferred `DataTemplate` so the row creates only the active subtree. Test a realised row as it is rebound to another item kind. [CheckMade Updates row fix](https://github.com/CheckMadeLtd/CheckMade/commit/0b9747af26c61e2e5cc9dda368dbdbfdf6b70a9e) (no public access)

## Translated rows keep the previous language

A live language switch can refresh view labels while leaving translated strings stored in a ViewModel or row unchanged. A binding refresh can re-read a getter, but a string translated earlier keeps its existing value. In CheckMade, this left dashboard data in English after switching the surrounding UI to German.

**Prevention.** Translate generated labels through the project's localisation service. Rebuild stored labels and rows from their source data on a language change. Switch languages with the populated screen open and check both the rows and surrounding controls. [CheckMade dashboard localisation fix](https://github.com/CheckMadeLtd/CheckMade/commit/0b400f51d7d34c16a4b9080c102056a463ab6b11) (no public access)

## A ViewModel update reaches controls on a worker thread

A property change raised from a worker thread can trigger a control update on that thread. In CheckMade, a logout continuation after `ConfigureAwait(false)` changed the active screen and triggered a native menu update off the UI thread.

**Prevention.** Marshal the UI-bound state change to the Avalonia dispatcher or the application's UI scheduler. Apply the same care to subscriptions that can notify from a worker thread. [CheckMade logout crash fix](https://github.com/CheckMadeLtd/CheckMade/commit/8440d2a88415105cbc60cf9bd54f77142984a2c9) (no public access)

## Row checkboxes fight DataGrid selection

A row checkbox handler that modifies selection can compete with the `DataGrid`'s own pointer handling. Posting the change to the dispatcher still leaves two code paths controlling selection.

**Prevention.** In extended selection mode, bind each checkbox two-way to its owning `DataGridRow.IsSelected`. When other controls need the selection, read it on `SelectionChanged`. For a select-all checkbox, derive its checked or indeterminate state from that same selection. [CheckMade grid selection fix](https://github.com/CheckMadeLtd/CheckMade/commit/33b2bdb05beb6b58f5c929afc9dbb9c9bb8f7dbe) (no public access)

## A tap target interferes with panning

A tappable child can consume the pointer press its parent needs to pan. When that child moves with the content, measuring travel relative to it can also make a drag look like a tap.

**Prevention.** Let the panning surface receive the pointer events. Measure press-to-release travel in stable view coordinates and activate the target only below the tap threshold. Test both gestures starting on the child. [CheckMade map marker fix](https://github.com/CheckMadeLtd/CheckMade/commit/73d4fd8bd1839a5885deaebaef83544da0919bbc) (no public access)

## Pull-to-refresh intercepts row taps

A refresh gesture can interpret slight movement during a tap as the start of a pull. In CheckMade on Android, this made part of the first row inside the refresh activation area hard to tap.

**Prevention.** Test taps near the top edge on supported touch devices. If the stock gesture conflicts with row input and refresh must start over a row, require clear downward travel while the list is at the top. Let the list handle the pointer, and keep the refresh indicator out of hit testing. [CheckMade pull-to-refresh fix](https://github.com/CheckMadeLtd/CheckMade/commit/abc32a21d77fefe329146f8914da10dea3a11def) (no public access)
