## Approach
- **Backtracking**: Fill each empty cell ('.') sequentially with digits '1'–'9' if valid.
- **Validation**: Check row, column, and 3×3 box for duplicates before placing a digit.
- **Recursion**: If placement leads to a full solution, return true; else backtrack (reset to '.') and try next digit.

## Edge Cases
- Board already fully solved (no '.') → immediately returns true.
- Cell with no valid digit → triggers backtracking to previous cells.
- Fixed pre-filled digits are never overwritten.