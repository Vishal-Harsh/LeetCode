## Core Approach
- Track loss counts for each player using a dictionary.
- Winners start at zero losses; losers get incremented.
- Partition players with 0 or 1 loss and sort by player ID.

## Edge Cases
- Winners only appear in wins → initialized to 0 losses.
- Players with 2+ losses are excluded from output.