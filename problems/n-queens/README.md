### Core Approach
- Uses backtracking to place queens column by column.
- Tracks attacked rows and diagonals using boolean arrays (leftRow, upperDiagonal, lowerDiagonal) for O(1) conflict checks.
- Recursively explores valid placements, appends solution when all columns are filled.

### Key Edge Cases
- `n=0`: Returns empty list (no queens).
- `n=1`: Single valid solution `["Q"]`.
- Small `n` values (2, 3): No solutions exist, correctly returns `[]`.