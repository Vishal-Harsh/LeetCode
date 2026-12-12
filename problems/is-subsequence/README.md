**Core Approach**
- Use two pointers, one for `s` and one for `t`.
- If characters match, advance `s` pointer; always advance `t` pointer.
- If `s` is fully consumed, it's a subsequence.

**Edge Cases**
- Empty `s`: Always returns `True` (vacuously a subsequence of any string).
- `s` longer than `t`: The loop exits, and `i < len(s)`, correctly returns `False`.
- Character not found in `t`: `i` won't reach end, correctly returns `False`.