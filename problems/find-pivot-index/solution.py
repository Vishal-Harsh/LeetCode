class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        left_sum = right_sum = 0
        for i in range(len(nums) - 1, -1, -1):
            if right_sum == left_sum:
                return i
            right_sum += nums[i]
        return -1