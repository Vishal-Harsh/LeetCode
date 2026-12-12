## Summary
- **Core approach**: For each number in [left, right], check if all its digits divide the number itself (digit ≠ 0 and number % digit == 0).
- **Key edge cases**:
  - Avoid division by zero: explicitly reject any number containing digit `0`.
  - Correctly handle single-digit numbers (e.g., 1–9 are self-dividing).
  - Use a helper function for clarity and avoid in-loop state bugs.