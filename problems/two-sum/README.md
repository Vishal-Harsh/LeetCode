## Approach & Intuition

The Two Sum problem requires finding two numbers in an array that add up to a target value. The optimal approach uses a **hash map (dictionary)** to achieve linear time complexity by trading space for time.

**Intuition:**
- For each number `x` in the array, we calculate its `complement = target - x`.
- If the complement already exists in our hash map (which stores previously seen numbers and their indices), we've found the pair.
- Otherwise, we add the current number and its index to the hash map for future lookups.

**Why this works:**
- Instead of using two nested loops (O(n²)), we leverage the dictionary's O(1) average-case lookup time.
- We only need to look backward (at previously seen elements) because the current element hasn't been 'available' for pairing yet.

## Complexity Summary

| Metric | Complexity | Reasoning |
|--------|-----------|-----------|
| Time | O(n) | Single pass through the array; each dictionary operation is O(1) on average. |
| Space | O(n) | In the worst case, all elements are stored in the dictionary before the pair is found. |

## Key Edge Cases Handled

1. **Duplicate values**: The hash map stores the most recent index for each value, ensuring the correct pair is returned (e.g., `[3, 3]` with target `6` correctly returns `[0, 1]`).
2. **Multiple valid pairs**: The problem guarantees a unique solution, so the first pair found is the answer.
3. **Negative numbers**: The algorithm handles negative values seamlessly since it's based on arithmetic complement, not value ordering.
4. **Zero or large values**: No special handling needed; the hash map approach is value-agnostic.

**Note:** The problem statement guarantees that exactly one solution exists, so the final `return []` is unreachable in valid test cases. It's included as a safeguard for robustness.