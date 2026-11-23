# Desktop and Mobile UI Design

Start with the project's design system and a working example of the component. Use the established spacing, type, radius and icon scales. When adding a shared component or changing its contract, update its design-system rule alongside the code.

## Make the screen easy to read and act on

- Lead with a clear title, group related controls more tightly than separate sections, and show a useful summary with a path to details.
- Give the primary action the strongest emphasis. Make rows and cards that open details recognisable as interactive. Confirm destructive actions in context.
- Pair status colour with a label or another visible cue. Use status colours consistently. Pair unfamiliar icons with text and give icon-only controls accessible names.
- Show the difference between an empty list and a search with no matches. Offer a next action where one exists. Show progress where work starts, such as a busy Save button or a loading indicator for the initial list.
- A returning user should be able to tell what an action will do. After a failure, say whether their work was saved and what to do next. If that takes a paragraph, look for a way to prevent the ambiguous state. Read the assembled message aloud, including counts and labels, and check platform terminology where it is unfamiliar.
- Give input a visible response before network or data-dependent work. Check with enough data to expose a slow first render. In C#, even an async handler can spend its first several hundred milliseconds encoding an image on the UI thread. Use asynchronous I/O and move expensive computation off that thread. If cancellation leaves a partial update, give essential cleanup a bounded opportunity to finish.
- Show validation beside the field, keep recoverable errors where users can act on them, and acknowledge success briefly. Keep blocking notices visible until the condition clears.
- Use brief motion to explain a change and respect the platform's motion preference. Check focus, hover, pressed, selected and disabled states when customising controls.

## Fit the interaction to the platform

Use spacious groups for tasks and details, and dense tables where users compare or edit many records. Preserve list context with a master-detail pane for desktop drill-in. Give desktop users hover feedback, keyboard traversal, tooltips for icons and truncated text, and context menus for common row actions. Provide sortable or resizable columns where they help. Keep Enter and Escape predictable, and give destructive actions a deliberate confirmation.

On touch screens, give frequent actions reachable, generous targets. A bottom sheet can become a desktop flyout, inline editor or dialog according to how much context the user needs. Put creation in a visible desktop toolbar and offer an explicit refresh action or live updates where touch uses pull-to-refresh.
