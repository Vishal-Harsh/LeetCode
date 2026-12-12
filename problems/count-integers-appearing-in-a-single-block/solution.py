class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        special = set(nums)
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                if nums[i] in set(nums[:i]):
                    special.discard(nums[i])
        return len(special)