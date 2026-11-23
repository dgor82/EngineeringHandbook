# .NET Libraries and Tools Pitfalls

We have encountered the following pitfalls in our projects and document them to help avoid the team falling into them repeatedly.

- [.NET Libraries and Tools Pitfalls](#net-libraries-and-tools-pitfalls)
  - [Polly](#polly)
  - [FluentAssertions and xUnit](#fluentassertions-and-xunit)
  - [Change code-inspection severity setting for missing enums in switch expressions](#change-code-inspection-severity-setting-for-missing-enums-in-switch-expressions)
  - [Surprising behaviours of Rider's solution monitor vs. jb inspection reports](#surprising-behaviours-of-riders-solution-monitor-vs-jb-inspection-reports)

## Polly

Set `RetryStrategyOptions.ShouldHandle` to retry only transient failures. Polly 8's default handles every exception except `OperationCanceledException`, which can retry permanent failures such as a rejected Telegram send. [Polly retry defaults](https://www.pollydocs.org/strategies/retry.html#defaults)

Classify an HTTP failure using its status when available. Unwrap known exception wrappers, and retry a failure with multiple causes only if every cause is transient.

```csharp
var retry = new ResiliencePipelineBuilder()
    .AddRetry(new RetryStrategyOptions
    {
        ShouldHandle = args => new ValueTask<bool>(IsTransientException(args.Outcome.Exception))
    })
    .Build();
```

## FluentAssertions and xUnit

Use xUnit's `Assert` for new tests.

- **Await async assertions.** Discarding the task from `Should().ThrowAsync<T>()` can hide a failed assertion. xUnit's analyzer catches unawaited xUnit assertions such as `Assert.ThrowsAsync<T>()`. [xUnit2021](https://xunit.net/xunit.analyzers/rules/xUnit2021)
- **Check which members are compared.** FluentAssertions' `BeEquivalentTo()` recurses, but declared types can hide concrete members. xUnit's `Assert.Equivalent()` compares public members, so unwrap values held behind non-public members before comparing. [FluentAssertions object graphs](https://fluentassertions.com/objectgraphs/) · [xUnit Assert API](https://api.xunit.net/v3/3.0.0/Xunit.Assert.html)
- **Assert domain state explicitly.** `Assert.Equal()` on entities that implement equality by ID can pass while their state differs. Assert the relevant fields or use a domain-specific assertion helper.

## Change code-inspection severity setting for missing enums in switch expressions

By default, ReSharper/Roslyn is set up to only hint at the missing explicit handling of 'NewValue'. In order to rule out ArgumentOutOfRangeException being thrown, we change the code-inspection severity setting to 'Warning'.

The exact wording of the relevant code-inspection setting is: `Some values of the enum are not processed inside switch expression and fall into default arm. This might indicate unintentional handling of all enum values added after the switch was introduced, consider handling missing enum values explicitly`

## Surprising behaviours of Rider's solution monitor vs. jb inspection reports

Rider's **Problems → All Solution Files** monitors compiler and inspection errors and warnings when solution-wide analysis and warning monitoring are enabled. **Current File** and **Code → Inspect Code** for a selected scope also show lower-severity findings such as suggestions. If the solution monitor is clear and you want a fuller review of the files you changed, inspect those files in Rider. [Problems window](https://www.jetbrains.com/help/rider/Problems_Tool_Window.html) · [Inspecting a specific scope](https://www.jetbrains.com/help/rider/Inspecting_Code_in_Specific_Scope.html)

`jb inspectcode` runs file-local inspections across the solution too. It reports suggestions and higher by default, or warnings and errors with `--severity=WARNING`. Its `--swea` setting controls analysis that needs the whole solution, such as checking for unused public members. When Rider and the CLI show different results, compare the severity filter and effective inspection settings first. [InspectCode settings](https://www.jetbrains.com/help/rider/InspectCode.html)
