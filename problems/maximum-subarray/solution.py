class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Kadane's algorithm: maintain current and global maximum
        current = maximum = nums[0]
        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])
            maximum = max(maximum, current)
        return maximum