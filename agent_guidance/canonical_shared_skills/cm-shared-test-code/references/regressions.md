# Reproduction and regression

When writing a test first, confirm it fails for the intended reason before implementing the behaviour. Repeat the same test after the change and confirm it passes.

## Reproducing a defect

1. Establish what the person relied on, what happened and which version they ran. Trace the failing request or state, configuration, preconditions and intended behaviour. A missing prerequisite or a new requirement can look like a defect. If the intended outcome is genuinely undecided, resolve the product choice with the owner.
2. Reproduce the distinguishing conditions in a test environment, including data shape, volume and arrival rate. Use synthetic inputs. When authorised to inspect personal records, examine them read-only in place. Keep those records out of fixtures and test accounts.
3. Use logs, recordings and the code to form a hypothesis. Make the focused test assert the observed wrong result and see it pass. Change the expectation to the required result and read the failure. A different value or an unrelated exception means the reproduction still needs work. For a falsely passing test, demonstrate the false pass and show the strengthened assertion catches it.
4. Fix the common cause and rerun the same test, retaining the expectation that states the correct rule. Exercise sibling inputs and other affected states. For a scaling fault, verify beyond the reported volume against the actual limit. Prefer a design that rules out recurrence. Update any documentation or existing expectations that encoded the defect.
5. Report the observed impact and the evidence for its extent. If an existing test turns red during development, explain why its expectation should change or correct the production edit. A test already detecting an unfinished change needs no duplicate regression case.
