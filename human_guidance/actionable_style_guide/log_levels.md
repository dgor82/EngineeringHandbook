# Log Level Definitions

In deciding which `LogLevel` to use, follow this guideline. 

## Concise

- **LogTrace** → execution flow, method entry/exit, correlation IDs
- **LogDebug** → temporary diagnostic details during active debugging
- **LogInformation** → permanent record of what the system DID (success case)
- **LogWarning** → expected but concerning outcomes
- **LogError** → unexpected failures
- **LogFatal** → catastrophic, unhandled failures

## Detailed / Narrative

- **LogTrace**: Records very low-level execution flow details, method entry/exit points, and correlation identifiers primarily for ephemeral sinks like console output and local development log files, enabling detailed runtime behaviour analysis.

- **LogDebug**: Captures detailed diagnostic information temporarily added to code while actively investigating specific issues, flowing to durable sinks in pre-production environments but filtered out in Production to avoid noise while providing the granular context needed to understand complex debugging scenarios.

- **LogInformation**: Records the permanent operational narrative of significant business events and system state transitions—what the application successfully accomplished—forming a durable audit trail in all environments that answers "what did the system do" questions during incident investigation without including implementation details.

- **LogWarning**: Logs expected but concerning outcomes where something didn't go according to the ideal path yet the system continues functioning correctly, indicating situations that may warrant investigation or represent accepted operational constraints depending on business context.

- **LogError**: Captures unexpected failures and exceptions that represent genuine defects or environmental problems from which the system may not be able to recover gracefully, requiring immediate investigation to restore correct functioning.

- **LogFatal**: Records catastrophic, unhandled exceptions that have bypassed all error recovery mechanisms and potentially derailed the entire application or processing loop, representing the highest severity failures that demand urgent attention.

## Explain a runtime decision

Include the facts an operator needs to reconstruct a decision. For a filter, give its threshold, how many items it considered, and a bounded sample of exclusions with reasons. For an external call, record why it was needed, a safe summary of what came back and what the service did next. Apply the same privacy limits to request bodies and returned data as to headers.

## Persistence is an environment config knob

The level a call site uses describes **what an event is** — it never changes with the environment. **Where an event persists** is a separate decision, made in the logging configuration for each deployable. For example, projects using Serilog configure this through its minimum-level settings.