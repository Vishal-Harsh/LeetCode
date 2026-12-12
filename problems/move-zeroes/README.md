## Approach & Intuition

The solution uses a **two-pointer technique** to move all zeroes to the end of the array while preserving the relative order of non-zero elements.

1. **First Pass (Move Non-Zeros to Front)**:
   - We maintain a pointer `low` that tracks the position where the next non-zero element should be placed.
   - We iterate through the array. Whenever we encounter a non-zero element, we swap/assign it to the `low` position and increment `low`.
   - After this pass, all non-zero elements are moved to the front of the array.

2. **Second Pass (Fill Remaining with Zeroes)**:
   - After the first pass, the positions from `low` to the end of the array contain positions that were originally occupied by zeroes (or were overwritten).
   - We simply fill these remaining positions with zeroes.

This approach is simpler and more intuitive than trying to swap elements in place during a single pass, and it guarantees that all non-zero elements retain their relative order.

## Complexity Summary

- **Time Complexity**: O(n)
  - We make two linear passes through the array: one to move non-zero elements and one to fill the rest with zeroes. Both passes are O(n), so the total is O(n + n) = O(n).

- **In-place**: O(1) extra space is used (only the `i` and `j` pointers).

## Example Trace

For `nums = [0, 1, 0, 3, 12]`:\n- Initial: `[0, 1, 0, 3, 12]`, `low = 0`
- `i=0`: `nums[0]=0` → skip
- `i=1`: `nums[1]=1` → set `nums[0]=1`, `low=1` → `[1, 1, 0, 3, 12]`
- `i=2`: `nums[2]=0` → skip
- `i=3`: `nums[3]=3` → set `nums[1]=3`, `low=2` → `[1, 3, 0, 3, 12]`
- `i=4`: `nums[4]=12` → set `nums[2]=12`, `low=3` → `[1, 3, 12, 3, 12]`
- Fill `nums[3]` and `nums[4]` with 0 → `[1, 3, 12, 0, 0]`\n
## Key Edge Cases Handled

1. **Array with all zeroes** – e.g., `[0, 0, 0]`: First pass finds no non-zero elements, `low` remains 0; second pass fills the entire array with zeroes (no change).
2. **Array with no zeroes** – e.g., `[1, 2, 3]`: First pass copies all elements in place; second pass fills nothing (since `low == len(nums)`). The array remains unchanged.
3. **Single element array** – e.g., `[0]` or `[5]`: Handled naturally by the loop; no swaps or fills needed.
4. **Empty array** – `[]`: The loops do not execute, and no modifications are made.

---

## Optimized Single-Pass Alternative

The two-pass approach above is optimal but a single-pass variant using swapping can also be used, which further reduces memory access. However, the two-pass approach for clarity reads cleanly and performs well in practice. The swap-based one-pass variant would look like:

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
```

Both approaches achieve O(n) time and O(1) space.