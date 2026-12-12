**Core Approach:**
- Use two pointers (i for s, j for t).
- Increment j always; increment i only when characters match.
- Return True if all chars of s are found in t in order.

**Key Edge Cases:**
- s is empty → always True (i == 0 == len(s)).
- t is shorter than s or lacks required chars → correctly returns False.
- Characters in s appear in t but not in ascending order → pointer logic skips mismatches safely.