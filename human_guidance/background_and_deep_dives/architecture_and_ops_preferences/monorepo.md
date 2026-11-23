# Monorepo and Selective Builds

For each project, we keep the server, clients, and shared domain code in one repository. A change to a shared type can update all its callers in the same commit. The whole team can own and review that change without coordinating releases across repositories.

A single repository still allows separate build and deployment jobs. For local work, a server-only solution configuration lets us build and run the backend without rebuilding the mobile apps. In CI, each job builds or publishes its deployable project along with that project's dependencies. The server job skips the mobile toolchain. Independent ownership, access, or release cycles can justify separate repositories.

## Dependency locking

NuGet's `packages.lock.json` records the exact versions restored, including packages pulled in by other packages. Locked mode uses those versions or fails. [NuGet dependency locking](https://learn.microsoft.com/en-us/nuget/consume-packages/package-references-in-project-files#locking-dependencies)

We leave lock files off for our applications. We declare versions in project configuration and use fast CI builds and tests to catch dependency regressions without maintaining lock files. The trade-off is that a later restore can pick different transitive versions.
