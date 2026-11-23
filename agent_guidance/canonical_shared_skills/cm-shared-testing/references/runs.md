# Running and interpreting checks

## Choose the next run

If preparing the full dataset delays user feedback, agree what a representative slice can demonstrate and prepare the rest independently. Keep the promised release coherent.

Use existing results and logs to identify the question a run will answer. Batch compatible fixes, compile before reserving a device, and reuse the build when its inputs and configuration match. Select focused tests while iterating. Account for indirect costs such as a browser or paid endpoint invoked by a test server. Use a stand-in only where it can demonstrate the property under test.

## Preserve the result

For delivery, run the repository's full prescribed check as supplied. Record the full log path at launch. Preserve the command's exit status through pipelines and summary generation and measure elapsed execution time. Report counts across harnesses, skips and reasons, retries, and the first decisive failure with its original message and trace. Distinguish a build that ran zero tests from a passing test run. For an interruption, report the last phase reached.

Investigate the first crash or timeout before treating all remaining tests as broken. Use the failing run to check order dependence, shared resources, timing and stale build products after restructuring. A green retry alone leaves the first failure unexplained.

## Investigate a slow or stalled run

Overlap independent work only when it needs neither the result nor a resource the run holds. Queue scarce resources and distinguish queue time from execution. If a run exceeds its usual duration, inspect fresh output and process activity. Capture diagnostics before stopping the process group and allow it to flush results and release devices. Bound the operation that hung so recurrence identifies the cause.

For a slow passing test, improve the measured bottleneck and time it again at the next useful run. For a timeout, control or speed up the operation before trusting the verdict. A generous upper bound belongs on a condition that normally finishes promptly.

## Verify delivery

Compare each promised behaviour with the evidence, including known failing cases. Verify the requested destination and version when installation or deployment is part of the task. A fast local implementation may leave written integration, GUI or live tests awaiting execution. Record them as pending. If the project's release policy allows reduced verification for urgent delivery, agree the risk with the authorised owner, exercise the changed behaviour directly, and track the full check and any correction through completion.

Coordinate a shared failure with the other author. Independent changes can share a full run on their combined revision when both authors can use the result. Identify the commits and components intended for delivery and agree before including another author's work.

When a commit records a delivered change, name the observable effect in its title and explain the reason in the body. Identify internal-only changes as such.
