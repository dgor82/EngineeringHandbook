
# Concurrency

DRAFT

Concise description of the different levels of concurrency in our solution and our handling of them. 
- [ ] Include definitions of terms 
- [ ] Refer to the missing await in function entry as an example. See comment in code. 
- [ ] restricted instances to 1 / caching / future upgrade - see [Review: is it time to allow multiple function instances?](https://github.com/CheckMadeLtd/CheckMade/issues/394) (no public access)

- [ ] azure guarantees / our assumptions - processes / instances vs threads  etc. see [Understand Application Server Concurrency](https://github.com/CheckMadeLtd/CheckMade/issues/157#issuecomment-2293150856) (no public access)
- [ ] db: one “system transaction” per request . Document default ACID Isolation setting 
- [ ] for the above, link to all relevant issues and discussions 
    - [ ] e.g. [2024-07-21 State vs. Cache / Potential Concurrency Issues](https://github.com/CheckMadeLtd/CheckMade/discussions/155) (no public access)
- [ ] Reading PoEAA, I'm wondering:
    - [ ] what is the default setting for the level of isolation (from ACID) for PostgreSQL? Strict or lax? See pp. 73-74
    - [ ] I'm assuming on every request a new DB connection is opened. Is this considered normal / best practice or a potential bottleneck? PoEAA recommends using a database connection pool (p. 80, but I suspect this may be outdated advice) 


## From meeting notes

2025-08-07 Paul on O/RM and Domain Model

### Concurrency 

If I have multiple instances of my server, I can have situations where different requests from a single user go to different instances. 

Offline Concurrency: not only two different users but also when different requests go to different instances!! 

There is a danger: some kind of assumption could worm itself into the code which knows that I only have one instances of the server. That can make things tricky later. I want to move to multiple instances before i NEED to move to multiple instances. Otherwise I will find what stops me at a point where I have no time. That’s intertwined with the question of performance testing. I want to know I’m getting close to that point before I hit it. 
This will come up during tech DD.

## Durable state and caches

We store durable server state in the database so a request can read it after a restart or from another application instance. An in-process repository cache saves database reads. Each process can reload an entry from the database when the entry is missing or stale. Caching immutable snapshots lets requests share the cached data while each request works with its own domain objects.

A load that read the database before a write can finish after the write invalidates the cache. Use a generation counter to detect invalidation during a load and retry before publishing or returning its result. For write-through updates, replace only the entry you read, for example with `ConcurrentDictionary.TryUpdate`, so a concurrent invalidation wins. Invalidate every cached projection that embeds changed data, including snapshots keyed by a different entity.

## Concurrent transitions and live clients

When a database update depends on the prior state, put that precondition in the update predicate. Treat zero affected rows as a conflict when the caller expected a transition. Otherwise a concurrent write can invalidate a check made before the update.

When a change removes a subscriber's access to an item, include previously eligible subscribers in the audience calculation for a removal notification. Send the updated snapshot only to subscribers who still have access. Use the same visibility policy for reads and notifications so clients can drop stale data without receiving restricted state.
