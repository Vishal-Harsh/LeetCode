class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        if not nums:
            return 0
        cur = max_len = 1
        for i in range(1, len(nums)):
            cur = cur + 1 if nums[i] > nums[i-1] else 1
            max_len = max(max_len, cur)
        return max_len
