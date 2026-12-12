## Approach & Intuition

The **Subsets** problem requires generating all possible subsets (the power set) of a given list of unique integers. The most straightforward approach is **backtracking**.

**Intuition:** For each element in the input array, we have two choices: include it in the current subset or exclude it. The number of subsets is 2^n (for n elements). We use recursion to explore all combinations, maintaining a `path` list that represents the current subset being constructed.

### Backtracking Strategy

1. **Start** with an empty subset `path = []`
2. **Recursive Step:** For each unvisited element (tracked by position in `path`):
   - Include it: append to `path`
   - Recurse to find subsets with this element
   - Exclude it: pop from `path` (backtrack)
3. **Base Case:** Add the current `path` to results at each recursive call (not just at the end), because every partial path is a valid subset.

This approach naturally generates all 2^n subsets without duplicates, and the path management ensures we explore all valid combinations.

## Complexity Summary

| Metric | Complexity | Explanation |
|--------|------------|-------------|
| Time | O(2^n × n) | 2^n subsets, each O(n) to copy into result |
| Space (auxiliary) | O(n) | Recursion depth is n, plus path array of size n |
| Space (output) | O(2^n × n) | Storing all 2^n subsets, each up to length n |

## Key Edge Cases Handled

- **Empty input (`nums = []`)**: Returns `[]`, which correctly has one subset—the empty set. The algorithm handles this because `backtrack([])` immediately appends the empty path and the for loop doesn't execute.
- **Single element (`nums = [1]`)**: Correctly returns `[[], [1]]`—the empty set and the set containing the single element.
- **Unique elements**: The problem guarantees unique integers, so no deduplication logic is needed. If duplicates were present, an additional `i > start and nums[i] == nums[i-1]` check would be required to skip duplicate branches.
- **Large inputs**: The exponential time complexity is inherent to the problem (output size is 2^n), so the algorithm is optimal in terms of the number of operations per output element.