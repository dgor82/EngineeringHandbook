## SQL 

### Cartesian Product Explosion from Independent One-to-Many Joins

When a single SQL query joins multiple independent one-to-many relationships against the same parent table, the result set grows multiplicatively rather than additively. For example, if LiveEvent has 50 roles and 20 zones joined independently (**neither FK-scoped to the other**), the query produces 50 × 20 = 1,000 rows per event — not 50 + 20 = 70. 

This is because SQL's join algebra enumerates all valid tuple combinations across the flat result set; it has no concept of "these axes are unrelated, don't cross them." The explosion compounds with each additional independent axis: adding 10 facilities per zone turns 1,000 rows into 10,000. 

**The fix is to split independent axes into separate queries** — one per relationship group that shares FK-scoping — and stitch the results together in application code. Axes that are FK-scoped (e.g., facilities scoped to a zone via facility.zone_id) multiply only within their parent's partition, not globally, and can safely coexist in the same query.