class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        return (max(nums) - 1) * (max(nums[:len(nums)-1] if nums.index(max(nums)) == 0 else nums[1:]) - 1) if max(nums) != len(nums) else 0