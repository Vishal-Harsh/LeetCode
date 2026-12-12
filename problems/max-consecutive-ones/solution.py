class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = current = 0
        for n in nums:
            current = current + 1 if n == 1 else 0
            max_ones = max(max_ones, current)
        return max_ones