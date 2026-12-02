# Persistence Design

## Domain invariants and database constraints

We enforce business rules when domain objects are created or changed. For rules that would leave stored data unreadable or unsafe to use, we also enforce them in SQL. The database check still runs when a migration or manual repair writes directly to a table. For example, the database can reject an unknown subtype discriminator or dates in the wrong order. A formatting rule for an email address usually stays in the domain because the application can still read and correct the stored value. A comment linking the domain check to the SQL constraint helps keep the two definitions in sync.

## Relational columns and JSONB

We use relational columns for IDs, relationships, and values we regularly filter or join on, or that the database needs to constrain. Details that the application normally reads and writes together fit in JSONB. For example, several kinds of entity can share one table with a column identifying the subtype. Each subtype stores its own fields in JSONB, so the table stays free of columns that are empty for most rows. Migrations and reports can still query inside the JSONB. If the application later needs to filter by a field regularly, that is a reason to give it a column of its own.

We stop short of third normal form where denormalising makes a common query simpler and the copied data can stay consistent. For example, if a role is permanently associated with one event, a record can store both the role ID and event ID. That lets an event query filter directly on the record without joining through the role. The IDs must agree when the record is written, but there is no risk of a later role reassignment leaving the copied event ID out of date.

## Why we use SQL without an O/RM

For the approach described here, we avoid object–relational mapping tools, including EF Core and micro-O/RMs such as Dapper. We write parameterised SQL and use our own C# code to read the result rows and construct domain objects. With PostgreSQL, Npgsql binds the parameters and exposes the returned rows. The mapping code lives in the persistence layer and calls the domain's usual constructors. A schema shaped around the domain keeps most of that mapping straightforward.

EF Core was a poor fit because its LINQ looks like LINQ to Objects while working differently. LINQ to Objects runs C# delegates over .NET objects. With EF Core, a query builds an expression tree that the database provider tries to translate to SQL. For instance, a call to a C# helper in `Where` can compile and then fail when the query runs because the provider cannot translate the helper. We use LINQ to Objects for collection queries in C# and SQL for database queries, so we have one set of LINQ semantics to reason about. Our domain types also stay independent of how EF Core expects entities to be mapped. [EF Core client and server evaluation](https://learn.microsoft.com/en-us/ef/core/querying/client-eval)

Dapper would save some code that reads columns into objects. The more involved part for us is assembling entities with several child collections. For those, we use separate queries and join the results by ID in C#. Dapper would still leave that work to us, and our existing mapping code is straightforward to maintain. [SQL join pitfall](../../actionable_style_guide/tech_specific/pitfalls_sql.md#cartesian-product-explosion-from-independent-one-to-many-joins)

We use database constraints for data integrity and keep business workflows in C# rather than stored procedures. This lets us test and change a workflow independently of the database schema.
