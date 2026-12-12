class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Step 1: Move all non-zero elements to the front
        # low tracks the position where the next non-zero should be placed
        low = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[low] = nums[i]
                low += 1
        
        # Step 2: Fill remaining positions with zeros
        for i in range(low, len(nums)):
            nums[i] = 0