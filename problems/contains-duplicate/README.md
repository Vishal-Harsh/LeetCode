## Approach & Intuition

The most efficient way to detect duplicates is to use a **hash set** (`set()`) rather than a dictionary/counter. We iterate through the list and check if the current number already exists in the set. If it does, we immediately return `True`. Otherwise, we add it to the set and continue. This allows **early termination** upon finding the first duplicate, which can be more efficient than counting all elements first.

**Why not use a `Counter`?**
Using a `Counter` (as in the original code) requires iterating through the entire list *and* then checking the maximum frequency, which is unnecessary work. A set-based approach with early exit is simpler, faster, and uses less memory in duplicate-heavy cases.

## Complexity Summary

| Metric | Value | Reasoning |
|--------|-------|-----------|
| **Time** | O(n) | Single pass through the list; each `in` check and `add` on a set is O(1) average. |
| **Space** | O(n) | The set stores at most `n` unique elements in the worst case (no duplicates). |

## Key Edge Cases Handled

- **Empty list (`[]`)**: The loop doesn't execute; returns `False` (correct, since there are no duplicates).
- **Single element (`[1]`)**: The loop runs once, no duplicate found; returns `False` (correct).
- **All elements identical (`[7, 7, 7]`)**: Returns `True` on the second element — early termination works correctly.
- **No duplicates (`[1, 2, 3, 4]`)**: All elements added to the set; returns `False` after full iteration.
- **Large numbers / negative numbers**: Handled naturally by Python's integer type and set semantics.

**Note on the original code:** The original approach using a dict/counter is functionally correct but suboptimal. It always processes the entire list and then calls `max()` on all values, which adds an unnecessary O(n) pass and uses more memory to store counts instead of just presence.