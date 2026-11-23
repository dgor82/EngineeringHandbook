# Culture and formatting

`FormattableString.Invariant()` for logs/telemetry **only when the interpolated string contains culture-sensitive values** (dates, numbers, currencies); default culture for user-facing. Concatenation trap: wrapping a concatenated interpolated string in a single `Invariant()` won't compile because concatenation converts each part to `string` first — wrap individual portions instead.

**Culture-invariant parse boundary:** Thread culture controls display formatting only. Any number/date formatted into a string that another component will *parse* (Avalonia geometry parsers, SQL, JSON-as-text, URL params) must use `CultureInfo.InvariantCulture` / `FormattableString.Invariant(...)`. Classic failure: `double.ToString("F2")` under de-DE yields `"0,50"`, which `Geometry.Parse` rejects.
