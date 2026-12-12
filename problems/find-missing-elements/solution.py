from typing import List

class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        if not nums:
            return []
        s = sorted(nums)
        min_val, max_val = s[0], s[-1]
        present = set(s)
        return [x for x in range(min_val, max_val) if x not in present]