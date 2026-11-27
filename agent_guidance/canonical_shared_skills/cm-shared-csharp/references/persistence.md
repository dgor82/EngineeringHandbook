# Persistence and format compatibility

**SQL Cartesian product explosion:** Joining multiple independent one-to-many relationships against the same parent table in a single query produces multiplicative row counts (e.g., 50 roles × 20 zones yields 1,000 rows). Each additional independent axis compounds the explosion. Fix: split independent axes into separate queries and stitch results in application code. Axes that are FK-scoped to each other (e.g., facilities scoped to a zone via `facility.zone_id`) can safely share a query.

## Domain Polymorphism
Choose the persisted representation from the subtype queries and integrity constraints. For example, PostgreSQL JSONB can hold subtype-specific fields when the common indexed columns remain relational.

## State transitions

Put a transition's prior-state precondition in the update predicate. Treat zero affected rows as a conflict when the caller expected the transition to succeed.

When a transition narrows visibility, use the canonical visibility policy on the before and after states. Notify formerly eligible subscribers to remove their local copy, and send the updated snapshot only to subscribers who still have access.

## Stored formats and wire protocols

Identify existing records wherever they are stored, consumers that update independently, and versions needed for rollback. If one release controls every reader and writer, prefer a lossless one-time migration and verify the converted values. Surface any data loss or stranded callers to the owner before choosing a transition.

For staggered releases, keep old readers and writers working through the rollout. Version the wire payload, including data forwarded by a relay. Have the endpoint that upgrades first support the agreed versions. Separate negotiation and per-version translation from domain rules. Give unsupported clients an actionable response. Set a support window with the deployment owner and add a check that fails when retirement is due.
