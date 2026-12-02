# Avalonia and Reactive MVVM

## AXAML and the Avalonia ecosystem

We chose AXAML with MVVM for our Avalonia apps and decided against C# markup via `Avalonia.Markup.Declarative`. C# made it easier to extract reusable view-building code and refactor it with normal IDE tools. Avalonia's documentation, examples, and ready-made controls largely assume AXAML, and Rider's live preview lets us see layout changes without launching the app.

At the time, hot reload for C# markup worked with only some view patterns. The markup library also had a single maintainer and lacked official Avalonia support. For something as central as writing views, we valued the preview and the framework's support more than the extra flexibility of C#.

## Why ReactiveUI with Rx.NET

We chose ReactiveUI with Rx.NET after considering R3. R3's API and performance were appealing, but we gave more weight to the integration with Avalonia. ReactiveUI already provided observable view-model properties and commands that fit Avalonia's bindings. It had a broader maintenance base and was the Avalonia team's recommendation at the time.
## Two directions of data flow

When the domain changes, the view model subscribes to those changes and updates the properties the view binds to. The subscription tells the view what to display as the model changes.

When a user acts, the view invokes a command on the view model. The command handles the action and calls into the domain, and its outcome can in turn update what the view displays. A subscription reports a change that already happened. A command expresses an intent that the application may accept or reject.

Compiled bindings work best against a ViewModel contract shaped for the screen. For example, an issue list can expose a typed presentation key for the icon and a translated label for the user. The icon still represents the same state in every locale. Preview and runtime data can use the same row type, which lets the preview exercise the actual binding paths.

## Resource scope and control templates

A running application loads the host's resources. A standalone preview may see a different scope. If a style works in the app and disappears in preview, check where its selectors and resource keys are loaded. When the same view needs different spacing or control sizes across hosts, a shared style can read dimensions through dynamic resources. That lets each host supply values even when the view-local style takes precedence over a host-level setter.

Work out which element paints a visual state before overriding it. For example, a Fluent button's visible background may be painted by its content presenter. A selector on the outer control can change one property while the template part still takes its value from a Fluent resource. Inspecting the active template tells you which property or resource each state uses. See [the custom hover example](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_avalonia.md#a-grey-flash-on-custom-button-hover).

## Measurement and virtualisation

Text trimming needs a finite width during measurement. A vertical list with horizontal scrolling enabled can offer its content unconstrained width, so a label has no reason to trim. Within a constrained row, a star-sized grid column can align labels and figures across rows. A dock panel can let a standalone label fill the space left by its fixed-width neighbours.

Scrollbar gutters also depend on the active template and framework version. Avalonia 12.1.1 corrected how `ScrollContentPresenter` accounts for padding in scroll layout. Check the installed version and template before carrying forward the workaround from the [scrollbar clipping pitfall](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_avalonia.md#overlay-scrollbar-clips-row-content). [Avalonia 12.1.1 release notes](https://github.com/AvaloniaUI/Avalonia/discussions/21887)

Virtualised lists can reuse a realised row for a different item. When the layout depends on item kind, check that the template choice updates on rebinding. A small optional badge can share a row layout. Substantial variants may warrant distinct templates, with shared controls for the pieces they have in common. See [the virtualised row pitfall](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_avalonia.md#hidden-layouts-make-virtualised-rows-expensive).

## Input and selection ownership

Pointer routing and hit testing are separate. Hit testing determines which element the pointer lands on, and routing determines which controls can observe or handle the event. A bare panel with a transparent background can receive input across its bounds. An overlay that stays mounted while closed needs its hit testing disabled so the user can interact with the content behind it. See [the panning pitfall](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_avalonia.md#a-tap-target-interferes-with-panning) for competing gestures on the same route.

Selection belongs to the control or model that can account for every input. In a plain templated `ItemsControl`, a parent ViewModel can manage selection and let items expose selection flags for binding. A `DataGrid` owns selection through its row containers, so checkbox and keyboard interaction can share the grid's selection model. See [the grid selection pitfall](../../actionable_style_guide/tech_specific/dotnet_ecosystem/pitfalls_avalonia.md#row-checkboxes-fight-datagrid-selection).

## Schedulers and reactive state

Schedulers govern a particular portion of the data flow. A ReactiveCommand can deliver results and execution notifications on the UI scheduler while assignments inside its asynchronous body run on a worker. Similarly, scheduling a collection binding's final output leaves upstream callbacks free to race while mutating shared state. CheckMade's Updates and To-Dos feeds moved their collection-mutating subscriptions onto one scheduler to serialise access to the lists and deduplication sets. See e.g. [CheckMade feed scheduling fix](https://github.com/CheckMadeLtd/CheckMade/commit/43565d272ebf6745523d2c69be1895bfc2c3d0ac) (no public access)

## Session boundaries

In an app that supports switching accounts or workspaces, a ViewModel can outlive the data it displays. Clear buffered data before the new session publishes its initial state. Reconnect the ViewModel to any feeds that were replaced at the boundary. End subscriptions from session-scoped ViewModels to app-lifetime publishers when the session closes.
