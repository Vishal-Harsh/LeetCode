# Group Anagrams Solution

## Approach & Intuition

The core insight is that anagrams share the same multiset of characters. To group anagrams efficiently:

1. **Canonical Key Generation**: For each string, sort its characters to produce a canonical form. For example, "eat", "tea", and "ate" all sort to "aet".
2. **Hash Map Grouping**: Use a hash map where the key is the sorted string and the value is a list of all original strings that match that key.
3. **Efficient Lookup**: This allows O(1) average-time insertion and lookup, making the overall algorithm efficient.

### Why Sort Characters?
- Sorting produces a deterministic, comparable representation for any anagram group.
- Two strings are anagrams if and only if their sorted forms are identical.

## Complexity Summary

| Metric | Complexity | Reasoning |
|--------|------------|-----------|
| **Time** | O(N · K log K) | Each of the N strings is sorted in O(K log K) time. |
| **Space** | O(N · K) | The hash map stores all strings, each of length up to K. |

## Key Edge Cases Handled

1. **Empty Input List**: If `strs` is empty, the result is an empty list. The loop simply doesn't execute, and `anagrams.values()` returns an empty list.

2. **Single-Character Strings**: Each single character forms its own group (or groups with identical characters). Sorting a length-1 string is trivial.

3. **Strings with Duplicates**: e.g., "aabb" and "abab" both sort to "aabb" and are correctly grouped together.

4. **Case Sensitivity**: The solution treats uppercase and lowercase as distinct characters (e.g., "Ab" and "aB" are *not* anagrams). If case-insensitive grouping is needed, lowercase the string before sorting.

5. **Non-ASCII Characters**: The solution works with any Unicode characters since Python's `sorted()` handles them appropriately based on Unicode code points.

## Alternative Approaches

- **Character Count Key**: Use a tuple of character counts as the key (e.g., using a `Counter` or a 26-element array). This runs in O(N · K) time, which is faster than sorting when K is large, but requires more code. The sorting approach is simpler and sufficient for most LeetCode constraints."