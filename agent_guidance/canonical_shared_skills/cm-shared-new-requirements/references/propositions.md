# Writing propositions

A proposition states a claim about every case in a defined domain. An example gives the owner a concrete way to check its meaning. Read the claim aloud and ask whether it rules out the failure that prompted it.

## Name the domain, conditions and guarantee

For example, for any response, if the parser returns a successful reply, the status must be between 200 and 299 inclusive. Equivalently, every other status must produce an error, whatever the body contains, assuming the parser always returns either success or error. This prevents an error body from appearing as an empty reply.

The converse would say every 2xx response succeeds. A malformed body shows why that needs another condition. Specify which valid responses must succeed and what callers can distinguish on failure. Check that the conditions can actually occur.

Some guarantees need no precondition. For example, for every session, time and idle timeout, the refreshed idle expiry must never exceed the absolute expiry. Try an unusually long timeout and a refresh exactly at expiry. The ceiling alone still permits immediate expiry on every refresh. If the intended result is the earlier of the absolute expiry and the new idle deadline, say so.

## Try the simplest wrong answer

For example, “every offered command requires a permission the caller holds” allows a system to offer nothing. If all eligible commands are required, say “a command is offered if and only if it is registered and the caller holds its required permission.” Check both directions separately. One prevents excess access, the other missing access.

Inspect the definitions the claim trusts. A command classified as read-only might still change data. The rule about the menu relies on correct classification and says nothing about direct invocation. Identify the actual effect that matters and the boundary that can establish it.

## Ask which states should be possible

For example, an attempt lifetime must be between five and sixty minutes inclusive. A constrained value type can carry that guarantee wherever the value travels. Check every route in, including defaults, deserialisation and stored data.

Identify mutually exclusive states and outcomes. For each case, specify which data is required and which must be absent. For example, an approved request has an approval reference, a rejected request has a reason and a pending request has neither. Check that these cases cover every permitted outcome. Leave the representation open unless it is part of the contract.

For a workflow, name the invariants, establish them at every starting point (including restore) and ask how each transition preserves them. For example, an edit must always refer to an existing item. Start empty, add an item, edit it, then clear completed items. If that removes the edited item, what happens to the edit? Check bulk operations, failures and late responses as well as the obvious commands. If the initial state satisfies a rule and every step preserves it, every reachable state satisfies it.

## Follow the next action

For example, redeeming a valid unused code succeeds and marks it used. Every attempt on that resulting state returns “already used”, even at the same instant, after expiry or after a clock correction. This specifies which error wins. State what remains unchanged on rejection and which side effects can happen only once.

Two requests might both read the original unused state. The sequential rule alone cannot settle that race. If at most one grant may be issued across concurrent requests, say so and ask for evidence at the persistence and delivery boundaries. Check retries after a lost response too.

## Can a different answer satisfy all the rules?

For example, group consecutive readings from the same sensor. For sensor IDs A, A, B, A the groups are [A, A], [B], [A]. What determines the answer for any input?

1. Concatenating the groups recovers the original readings in order, including duplicates.
2. Every group contains at least one reading.
3. Every reading in a group belongs to the same sensor.
4. Adjacent groups belong to different sensors.

Without the fourth rule, one group per reading passes. Together the rules force a boundary at every change of sensor and forbid one everywhere else. They also settle empty input. Check both that an answer exists and that the rules exclude every materially wrong answer. Where several outcomes are acceptable, describe the permitted variation.

A precise claim can still describe the wrong product. Compare it with the owner's examples and intended effect. Examples and generated cases can falsify a universal claim. A proof covers the stated domain under its assumptions. Neither establishes the adequacy of the specification or the behaviour of an external dependency.
