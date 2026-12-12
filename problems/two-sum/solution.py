from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Find the indices of two numbers in the array that sum to the target.
        Uses a hash map to store complements in O(1) lookup time.
        """
        num_map: dict[int, int] = {}
        
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i  # Store current number's index for future lookups

        return []  # Problem guarantees a solution exists, but for type safety