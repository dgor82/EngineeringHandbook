# Domain Modelling

## Where behaviour belongs

Put a business rule near the data it protects. For example, an `Order` can expose `Cancel()` and keep its status setter private. The method checks the current status and makes the transition in one place, so a web endpoint and a background job enforce the same rule. A coordinator loads the order, calls `Cancel()`, and saves the change through a repository. A read-only order snapshot can expose the status directly because its job is to describe the result.

Choose infrastructure and configuration at the system boundary. Suppose an import process looks for order files in a directory. A general-purpose directory watcher can accept a file predicate and report matching paths. The import code supplies the predicate and handles the order format. Switching folders or file conventions then leaves the watcher and order rules intact. An interface can expose the dependency across layers while the concrete file-system implementation stays internal.

Apply the same ownership test to smaller types. If `Price` can parse an input using its own rules, a named factory keeps construction and validation together. When parsing requires external context, such as looking up an account's currency, the caller can resolve that context before it constructs the value.

## Runtime values and type parameters

We considered making trade-scoped roles generic, for example `RoleType<TTrade>`, to catch invalid combinations of roles and trades at compile time. We dropped the idea because a trade is a value chosen for each role. The generic design would have turned each trade into a C# type just to carry a fact about the role. That would multiply the types we had to serialise while callers still received the trade as a value at runtime.

The current model puts the trade on the role itself. For example, `RoleType.AtTrade.Engineer(Trade Trade)` requires a trade at construction, and the same record type represents engineering roles in different trades.

## Aggregate references

Two objects that refer to each other are harder to construct and load independently. A serialiser following that cycle can fail or recurse indefinitely. An ID can express a relationship across aggregates when the caller only needs to identify the other entity.

Sometimes the caller needs data from the other entity. In CheckMade, `LiveEvent` contains a collection of `RoleCore` objects, and each role's `AtLiveEvent` points to `LiveEventCore`. The core holds the event's identity, name, dates, and venue, and validates date changes. The roles and positions stay on the full `LiveEvent`, so the role can read the event dates without bringing the event's role collection back into its own object graph.

## A shared language with multilingual stakeholders

We use English in source code so developers and reviewers who speak different languages can work with the same domain terms. A bilingual glossary maps the terms domain experts use to the names in the code. For example, a German-speaking stakeholder and an English-speaking developer can refer to the same role without inventing a new translation in each conversation. The UI uses the wording that is natural for its users. [Domain-driven design in the style guide](../../actionable_style_guide/engineering_practices.md#domain-driven-design-ddd)
