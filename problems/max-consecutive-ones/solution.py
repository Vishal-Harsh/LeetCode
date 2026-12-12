class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = max_ones = 0
        for num in nums:
            count = count + 1 if num == 1 else 0
            max_ones = max(max_ones, count)
        return max_ones