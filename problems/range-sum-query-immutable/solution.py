from typing import List

class NumArray:
    def __init__(self, nums: List[int]):
        # Build prefix sum array where prefix[i] = sum of nums[0..i-1]
        self.prefix = [0]*(len(nums)+1)
        for i, num in enumerate(nums, 1):
            self.prefix[i] = self.prefix[i-1] + num

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right+1] - self.prefix[left]  # O(1) query