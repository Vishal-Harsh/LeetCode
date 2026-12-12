### Core Approach
- Sum each customer's assets and track the maximum.
- Uses generator expression inside `max()` for concise iteration.

### Key Edge Cases
- Empty input: assumes problem constraints (non-empty accounts).
- Negative values: handled naturally by `max` and summation.