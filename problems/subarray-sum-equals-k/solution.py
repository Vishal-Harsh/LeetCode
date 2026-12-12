from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # prefix_sum -> frequency
        freq = {0: 1}
        total = 0
        count = 0
        for num in nums:
            total += num
            if total - k in freq:
                count += freq[total - k]
            freq[total] = freq.get(total, 0) + 1
        return count