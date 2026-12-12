## Approach & Intuition

This problem can be solved optimally by working backwards from the end of the merged array. Since `nums1` has enough space at the end (the zeros) to hold the merged result, we can fill it from right to left. By always comparing the largest remaining elements from both arrays and placing the larger one at the current position `k`, we avoid overwriting unprocessed elements in `nums1`. After one of the arrays is exhausted, any remaining elements in `nums2` (if any) are simply copied to the remaining positions in `nums1`. No additional array is needed since `nums1` is modified in-place.

## Complexity Summary

- **Time Complexity:** O(m + n) — Each pointer `i` and `j` moves at most `m` and `n` steps respectively.
- **Space Complexity:** O(1) — Only three integer pointers are used; no auxiliary data structures.

## Key Edge Cases Handled

1. **n = 0:** If `nums2` is empty, the first while loop may terminate, and the second loop is skipped since `j = n - 1 = -1`. The result is simply `nums1` unchanged.
2. **m = 0:** If `nums1` has no valid elements, `i = -1`, so the first loop is skipped entirely. The second loop copies all of `nums2` into `nums1`.
3. **All elements in `nums1` > all elements in `nums2`:** The first loop places all of `nums2`'s elements first (from the right), and the remaining `nums1` elements are already in place.
4. **All elements in `nums2` > all elements in `nums1`:** The first loop places all of `nums1`'s elements (from the right), and the second loop copies the remaining `nums2` elements to the left positions.
5. **Interleaved elements:** The standard case where elements from both arrays are mixed; the comparison ensures correct ordering.

The algorithm guarantees that `nums1` is fully merged and sorted in-place after execution.