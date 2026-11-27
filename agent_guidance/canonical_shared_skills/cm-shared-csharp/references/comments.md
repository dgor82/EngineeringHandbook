# Code comments

- **Default: no comments** — code is documentation.
- **Never write comments that explain *what* the code does.** The code itself should be clear enough. If you feel the need for a "what" comment, refactor the code to be self-explanatory instead (e.g., through better names, smaller functions or clearer structure).
- **Only write comments that explain *why*** — the reasoning, intent, or non-obvious constraints behind a decision.
- **Permitted exceptions:** config/externalities (explaining external system behavior), XML docs on deep public methods (`summary` tag usually sufficient), when refactoring would genuinely obscure more than clarify.
- Place a surviving rationale at the branch, function or constant it constrains. Name the rejected alternative and its consequence when that explains the choice, or link directly to the governing contract.
- Prefer extracting well-named helper functions over comments.
