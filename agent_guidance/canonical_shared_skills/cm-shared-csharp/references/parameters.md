# Parameters, units and literals

- If a value is always the same, make it a constant, not a default parameter. Default parameters are for libraries/frameworks offering a sensible default that callers may legitimately override. In business logic, a value that never varies is a fixed rule — express it as a constant, not a falsely configurable parameter.

Require a caller-owned business choice explicitly. Use a named argument when a literal or boolean would hide its role at the call site, for example `includeArchived: true`.

## Magic Values
Extract into named constants. The name must convey the semantic purpose, not restate the value. `MaxRetries = 3` is good; `Three = 3` or `ConnectTimeout5000 = 5000` is pointless. Place private constants at the end of the class/file scope.

## Units
Always make units explicit — in constants, variables, parameters, and return types. Prefer strong types over naming conventions, and naming conventions over bare numbers. For example: `timeout = TimeSpan.FromMilliseconds(500)` > `timeoutMillis = 500` > `timeout = 500`.

## Optional Members
Non-collection optional members use `null`; optional collections use empty (never nullable collections).
