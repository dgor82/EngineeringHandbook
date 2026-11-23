# ViewModel lifetimes

- Inspect the registrations or navigation code to establish whether a screen instance is reused.
- Supply per-navigation data on entry to a reused screen, for example through `Load(snapshot)`. Initialise transient screens at construction.
- When a deep link reopens the active screen, preserve its prior back target. Capturing the active screen as its own back target makes back navigation a no-op.
- Clear buffered state in long-lived ViewModels at session reset, before the next session publishes initial data. Keep an outer subscription stable when replacing the underlying session feed. Dispose session-scoped ViewModel subscriptions to app-lifetime publishers when the session ends.
