from typing import List

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        low, high = max(weights), sum(weights)
        while low < high:
            mid = (low + high) // 2
            # Check if it's possible to ship within 'days' with capacity 'mid'
            curr_load = 0
            required_days = 1
            for w in weights:
                if curr_load + w > mid:
                    required_days += 1
                    curr_load = w
                else:
                    curr_load += w
            if required_days > days:
                low = mid + 1
            else:
                high = mid
        return low