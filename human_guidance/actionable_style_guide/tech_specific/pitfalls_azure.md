# Azure Pitfalls

## Key Vault

### Key Formatting Notes

- Azure Key Vault secret names allow letters, digits, and hyphens. Use a single hyphen (`-`) as a word separator in Key Vault. Use camelCase for names that also need to work as Unix environment variables. [Azure resource naming rules](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/resource-name-rules#microsoftkeyvault)
- For nested .NET configuration, use double hyphens (`--`) in the Key Vault secret name. The .NET Key Vault configuration provider loads `SecretsAreaOrCategory--Key` as `SecretsAreaOrCategory:Key`. [Azure Key Vault configuration provider](https://learn.microsoft.com/en-us/aspnet/core/security/key-vault-configuration?view=aspnetcore-10.0#bind-an-array-to-a-class)
