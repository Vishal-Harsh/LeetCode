### Approach
- **Two pointers** (`i` from start, `j` from end) identify the next alphabetic characters from each side.
- Swap them, then move both pointers inward.
- Non-letter characters are skipped automatically by the inner `while` loops.

### Edge Cases
- Strings with no letters (all non-alpha): pointers cross without swapping.
- Single-character or empty strings: loop doesn’t execute.
- Mixed letters and non-letters: only letters are swapped in reverse order.