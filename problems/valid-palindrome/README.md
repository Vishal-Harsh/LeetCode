## Approach & Intuition

The solution uses a **two-pointer technique** to check if a string is a valid palindrome. Instead of creating a new filtered string (as in the original code), which would use extra space, we iterate from both ends of the original string simultaneously.

### Key Steps:

1. Initialize two pointers, `left` at the start and `right` at the end of the string.
2. Move the `left` pointer right until it points to an alphanumeric character.
3. Move the `right` pointer left until it points to an alphanumeric character.
4. Compare the characters at `left` and `right` (case-insensitive). If they don't match, return `False`.
5. Move both pointers inward (`left += 1`, `right -= 1`) and repeat until the pointers meet or cross.
6. If all comparisons pass, return `True`.

This approach avoids unnecessary memory allocation and is more efficient than building a new string.

## Complexity Summary

- **Time Complexity**: O(n), where n is the length of the input string. Each character is checked at most once as the pointers move inward.
- **Space Complexity**: O(1). Only a constant amount of extra space is used for the pointers and loop variables.

## Key Edge Cases Handled

1. **Empty string**: Returns `True` since there are no characters to compare.
2. **String with only non-alphanumeric characters**: Both pointers skip all characters and meet/cross, returning `True`.
3. **Case-insensitive comparison**: Uses `.lower()` to ensure 'A' and 'a' are treated as equal.
4. **Spaces and special characters**: Skipped over by the inner while loops.
5. **Single alphanumeric character**: The pointers meet, and the loop exits, returning `True`.

This solution is optimal for the problem, leveraging the two-pointer technique to achieve O(1) space complexity while maintaining O(n) time complexity.