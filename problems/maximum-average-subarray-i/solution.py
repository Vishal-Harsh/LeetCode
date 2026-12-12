from typing import List

class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # Initialize with the sum of the first k elements
        cur_sum = sum(nums[:k])
        max_avg = cur_sum / k
        
        # Slide the window using a for loop from k to len(nums)-1
        for i in range(k, len(nums)):
            cur_sum += nums[i] - nums[i - k]
            max_avg = max(max_avg, cur_sum / k)
        
        return max_avg