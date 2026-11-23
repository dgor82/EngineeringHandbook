# Build and repository configuration

Use the repository’s line-ending settings when present. For a new cross-platform repository, LF is a consistent default. In multi-project .NET builds, common assembly settings can live in `Directory.Build.props`.

## Azure Key Vault

- Use only ASCII letters, digits, and hyphens in secret names. Use `-` between words or camelCase for name segments also used in Unix environment variables.
- Use `--` between nested .NET configuration segments in the secret name. The Key Vault configuration provider maps e.g. `SecretsArea--ApiToken` to `SecretsArea:ApiToken`.
