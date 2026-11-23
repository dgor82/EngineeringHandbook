# Production Database Migrations

## Compatibility and locking

We design schema migrations so the old application can still run against the changed database. That allows a rolling deployment and gives us a way to roll back the application without first undoing the database change. For example, we can add a new column, migrate reads and writes to it, and drop the old column after the apps that rely on it have been retired. JSONB can spare us a schema migration when a detail changes. The code may still need to read older JSON, or we may need to backfill it. [Relational columns and JSONB](persistence_design.md#relational-columns-and-jsonb)

A normal PostgreSQL index build blocks writes to the table until it finishes. `CREATE INDEX CONCURRENTLY` lets writes continue, takes longer, and runs outside a transaction block. Locking problems can be invisible on a small development database. A restored production snapshot gives the migration a realistic amount of data, and concurrent traffic shows whether it blocks ordinary reads or writes. The rehearsal can also show how long recovery takes if the change fails. [PostgreSQL index creation](https://www.postgresql.org/docs/18/sql-createindex.html)

## When to automate migration tests

We write automated tests for a migration when they help us get a transformation right or catch regressions in a path we will run again. For a simple one-off repair, a rehearsal with before-and-after checks can be enough. A complex transformation may still warrant automated checks even if it runs once, especially if an error would be hard to reverse. Repeated upgrades and shared migration helpers have the added benefit that the same tests can catch future regressions.

## Stored formats and independently updated clients

When one release controls every copy and consumer, a lossless conversion can keep historical exceptions out of the current model. Check that existing records retain their meaning and that rollback remains possible where required. Identify potential loss and affected callers before choosing the transition.

A mobile client may continue sending the old payload after the server updates, even through a relay. Version the payload, let the first endpoint to upgrade handle the supported versions, and translate at the boundary. Agree how long old clients remain supported, add an executable check for the retirement date and tell an unsupported client how to recover.
