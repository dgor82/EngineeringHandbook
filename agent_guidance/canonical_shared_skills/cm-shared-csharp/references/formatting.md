# Culture and formatting

`FormattableString.Invariant()` for logs/telemetry **only when the interpolated string contains culture-sensitive values** (e.g., dates, numbers or currencies); default culture for user-facing. Concatenation trap: wrapping a concatenated interpolated string in a single `Invariant()` won't compile because concatenation converts each part to `string` first — wrap individual portions instead.

**Culture-invariant parse boundary:** Thread culture controls display formatting only. Use `CultureInfo.InvariantCulture` or `FormattableString.Invariant(...)` when writing a number or date to a string that another component will parse, such as an Avalonia geometry value, SQL statement, hand-built JSON payload or URL parameter. Classic failure: `double.ToString("F2")` under de-DE yields `"0,50"`, which `Geometry.Parse` rejects.
