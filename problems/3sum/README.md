## Approach & Intuition

The **3Sum** problem requires finding all unique triplets in an array that sum to zero. A brute-force O(n³) approach would be too slow, so we use a **sorted two-pointer technique** for O(n²) efficiency.

### Step-by-Step Strategy:

1. **Sort the Array**: Sorting allows us to use two pointers and easily skip duplicates.
   - Time: O(n log n)

2. **Iterate with the First Pointer (`i`)**:
   - For each index `i` from `0` to `n - 3`, treat `nums[i]` as the first element of the triplet.
   - **Skip duplicates**: If `nums[i] == nums[i - 1]`, continue to avoid duplicate triplets.

3. **Two-Pointer Search for Remaining Two Elements**:
   - Initialize `left = i + 1` and `right = n - 1`.
   - Compute `total = nums[i] + nums[left] + nums[right]`:
     - If `total < 0`: increment `left` to increase the sum.
     - If `total > 0`: decrement `right` to decrease the sum.
     - If `total == 0`: record the triplet, then **skip duplicates** for both `left` and `right` by advancing them past any identical values.

4. **Return All Unique Triplets**.

This ensures each triplet is found exactly once, and the algorithm runs in optimal O(n²) time.

## Complexity Summary

| Metric              | Value     | Reasoning                                                                 |
|---------------------|-----------|---------------------------------------------------------------------------|
| **Time Complexity** | O(n²)     | Sorting is O(n log n), but the nested loop with two pointers dominates at O(n²). |
| **Space Complexity**| O(1)      | We use only a constant amount of extra space (excluding the output list).    |

## Key Edge Cases Handled

1. **Less Than 3 Elements**: The loop `range(len(nums) - 2)` naturally handles cases where `len(nums) < 3`, returning an empty list.
2. **Duplicate Values**: By skipping duplicate `nums[i]`, `nums[left]`, and `nums[right]`, we ensure no duplicate triplets are added to the result.
3. **Negative, Zero, and Positive Numbers**: The two-pointer approach correctly adjusts based on the computed sum, handling all sign combinations.
4. **Large Arrays**: The O(n²) approach is efficient enough for arrays up to ~10⁴ elements, avoiding the O(n³) brute-force bottleneck.