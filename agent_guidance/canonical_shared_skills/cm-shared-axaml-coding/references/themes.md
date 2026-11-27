# Themes, resources and control templates

**Suppress the FluentTheme grey hover flash on custom-styled buttons** — a `Button` that paints its own hover background flashes FluentTheme's default grey `pointer-over` fill for a frame on mouse-over unless you take control of the content-presenter in *every* state. Use a hover brush declared in the view or theme (shown here as `RowHoverBrush`): pin the presenter background explicitly in the base state and the hover/pressed states, and **do not** put a `BrushTransition` on it — the transition is what animates the stock grey in.
```xml
<Style Selector="Button.my-row /template/ ContentPresenter#PART_ContentPresenter">
  <Setter Property="Background" Value="Transparent"/>   <!-- base: pin it, no Transitions -->
</Style>
<Style Selector="Button.my-row:pointerover /template/ ContentPresenter#PART_ContentPresenter">
  <Setter Property="Background" Value="{StaticResource RowHoverBrush}"/>
</Style>
<Style Selector="Button.my-row:pressed /template/ ContentPresenter#PART_ContentPresenter">
  <Setter Property="Background" Value="{StaticResource RowHoverBrush}"/>
</Style>
```
Setting only `:pointerover` (leaving the base presenter background to FluentTheme) or adding a `BrushTransition` re-introduces the flash. A fully-transparent hover row (no colour change) just sets the base presenter `Background` transparent and stops there.

**Resource scope.** A style merged at application startup can be missing in a standalone preview. If a class works at runtime but appears unresolved in the previewer, check the view’s style includes and referenced assembly. Include a class-only dictionary where needed. Keep expensive font and geometry resources at application scope. Check each referenced geometry key against the loaded resources.

**Theme and density.** Use theme-aware brush resources for values that change with dark/light mode. For example, a converter that creates a brush from the current colour can freeze that colour across a theme switch. For a control shared between platform hosts, resolve platform-specific dimensions through `DynamicResource` when a nearer view style would override the host's setters. Verify the control in each supported theme and host.

**Template precedence.** If a setter has no effect on a Fluent control, inspect the active control template for the theme resource bound to that part. Override that resource at the appropriate scope.
