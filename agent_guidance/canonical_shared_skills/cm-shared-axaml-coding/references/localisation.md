# Localisation

Use the project's localisation mechanism when present, covering the locales supported on each target. If localisation is new, keep translatable copy together and separate it from data keys. Give plurals their own translations. Choose date and time formats according to whether the user needs an instant, an elapsed duration or freshness.

A live language change must update both computed labels and stored display strings. Raising `PropertyChanged` re-evaluates getters, but a list of pretranslated rows must be rebuilt from its source data. For example, combine the row source with a language-change observable seeded with the current language. Test a switch while the view remains open.
