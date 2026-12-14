# Test names

**Unit tests:** State the rule being validated — a general truth that holds regardless of specific data. Describe behaviour, not implementation.
- Good: `ExpiredCouponIsRejectedAtCheckout`, `FreeShippingAppliesAbove50Dollars`
- Bad: `TestApplyCouponThrowsExceptionWhenExpired`, `ReturnsTrue`, `HandlesInvalidInput`

**Integration tests:** State the specific fact being verified — including the concrete subject and expected outcome. ITs are pinned to real-world data, not abstract rules. Be specific but keep names reasonably concise — favour clarity over exhaustive detail.
- Good: `UserWithExpiredSessionIsRedirectedToLogin`, `PostgresTimestamptzPreservesUtcOffset`
- Bad: `ExtractsKnownAttributeValuesFromProductPage`, `IntegrationTestForLogin`

**General rules:**
- Avoid parasite words: "test", "should", "returns", "must". State the fact directly.
- Never use vague words like "correct", "expected", "proper", "valid", "right", "known". Spell out what the actual outcome is.
- Good: `LoyaltyDiscountIs10PercentForGoldMembers`
- Bad: `CorrectDiscountForGoldMembers`, `ShouldReturnFreeShippingWhenTotalIsAbove50`
