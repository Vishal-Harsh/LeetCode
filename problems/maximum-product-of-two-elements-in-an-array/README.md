- **Core Approach**: The optimal solution is to multiply the two largest elements minus one each, so we find the top two largest values.
- **Key Edge Cases**: Ensure at least two elements exist; handle cases where the maximum appears twice (both can be used).

**Better optimized clean code**:
```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float('-inf')
        for n in nums:
            if n > max1:
                max2 = max1
                max1 = n
            elif n > max2:
                max2 = n
        return (max1 - 1) * (max2 - 1)
```