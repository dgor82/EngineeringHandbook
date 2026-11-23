# Cache consistency

**Cache invalidation race (invalidate-then-lazy-reload):** A cache that invalidates by clearing an entry and repopulating lazily on the next read can still serve stale data under concurrency: an in-flight load whose DB read executed *before* a mutating write committed completes *after* the matching invalidation and hands pre-write data to its caller, which may bake it into a longer-lived snapshot (e.g. a reconnect's freshly assembled full state). Guard reads with a monotonic generation/epoch bumped on every invalidation — discard and reload any load whose generation changed while it was in flight. Make write-through (transform-in-place) commit via compare-and-swap (`ConcurrentDictionary.TryUpdate` against the entry that was read), not a blind index-set, so a concurrent invalidation wins and the next read reloads from the source of truth.

Invalidate every cached projection that embeds changed data, including snapshots keyed by a different entity.
