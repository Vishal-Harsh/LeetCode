**Core Approach:**
- Binary search on the number of days to find the minimum where `m` bouquets of `k` consecutive flowers can be made.
- In each iteration, simulate whether `m` bouquets can be formed by counting consecutive bloomed flowers and decrementing the count when it reaches k.

**Key Edge Cases:**
- If `m * k` exceeds the total number of flowers, return -1.
- If `m` is 0 or `k` is 0, handle appropriately (not explicitly in code but logically considered).