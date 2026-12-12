class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        ans = 0
        for x in nums:
            if x - 1 in nums:
                continue
            length = 1
            current = x
            while current + 1 in nums:
                current += 1
                length += 1
            ans = max(ans, length)
        return ans