Core approach: sort the list, build a set of present values, then collect all integers between min and max not in the set.

Key edge cases:
- Empty input returns `[]`.
- Single element returns `[]` since there are no integers between min and max.