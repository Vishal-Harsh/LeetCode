## Summary
- **Core Approach**: Uses a set of unique numbers for O(1) lookups. Only starts counting from elements that are the beginning of a sequence (i.e., `x - 1` is not in the set). Then extends the sequence forward while the next number exists.
- **Key Edge Cases**:
  - Empty array → returns `0`.
  - Duplicates are handled naturally by converting to a `set`.
  - Single element → returns `1`.