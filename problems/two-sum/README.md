## Approach & Intuition

The problem asks for indices of two numbers in an array that add up to a target value. 

**Naive Approach**: Brute force would check every pair (O(n²)). 

**Optimized Approach**: Use a hash map to store numbers we've seen so far along with their indices. For each number `x`, check if its *complement* (`target - x`) is already in the map. If it is, we found a valid pair. If not, store `x` in the map and continue.

This works because:
1. We process each element once, maintaining a "seen" dictionary.
2. For the current element, we check if a previous element could form a valid pair with it.
3. By returning `[index_of_complement, current_index]`, we preserve the correct index order.

## Complexity Summary

| Metric | Value | Explanation |
|--------|-------|-------------|
| **Time** | O(n) | Single pass through the array; hash map operations are O(1) on average. |
| **Space** | O(n) | Hash map can store up to n entries in the worst case (before finding the pair). |

## Key Edge Cases Handled

1. **Complement equals current number**: E.g., `nums = [3, 3], target = 6`. The first `3` is stored, and when the second `3` is processed, its complement `3` is found in the map, correctly returning `[0, 1]`.
2. **Duplicates**: Different indices with the same value are handled correctly because we store indices, not just values.
3. **No solution**: The problem states there is always exactly one solution, but the code returns an empty list if none is found (defensive programming).
4. **Negative numbers**: Works correctly since hash maps handle negative keys without issue.
5. **First or last element being part of the solution**: Handled naturally by the single-pass logic — the complement of the first element will be found when its partner is encountered later (or vice versa).