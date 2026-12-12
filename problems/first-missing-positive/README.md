## Explanation
- **Core Approach**: Sort the array to sequentially track the smallest positive missing integer. Start from `1`, and increment (`expected`) only when the current number matches. Early exit upon encountering a value larger than `expected`.
- **Edge Cases**:
  - All elements are negative or zero (returns `1` or continues to end).
  - All required positives are present until the end (returns `math` length where `math >= 1`).
  - Duplicate positives: ignored naturally by matching logic.