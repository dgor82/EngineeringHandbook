# Full Multi-Tenancy

We use full multi-tenancy for our SaaS applications. All tenants use the same application deployment and the same database. One team operates one stack, monitors it in one place, and rolls out an application or schema change once for everyone. Adding a customer does not create another stack for the team to maintain.

A separate stack per tenant gives each tenant its own infrastructure and data. It also multiplies deployments, monitoring, maintenance, and upgrades. Sharing the application while giving each tenant a separate database or schema still leaves the team provisioning and upgrading those databases or schemas individually. For a small engineering team, running one shared stack is worth the extra work of enforcing tenant isolation in the application and database.

The trade-off is that we enforce tenant isolation in software. Authorisation and SQL queries enforce which tenant's data an operation can see or change. Cache keys and background jobs carry that same tenant boundary. The application can run on more than one instance while still sharing one database across tenants. [Concurrency and shared state](../engineering_concepts/concurrency.md)
