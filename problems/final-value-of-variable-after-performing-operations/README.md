## Core Approach
- Use a generator expression to sum `+1` for incremental ops (`'X' in op`) and `-1` otherwise.
- Single-pass, no explicit counter needed.

## Edge Cases
- All ops are incremental or decremental → handled naturally.
- Mixed ops → correctly sums to net change.