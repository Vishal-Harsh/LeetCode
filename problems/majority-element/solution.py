from typing import List
from collections import Counter

class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        """
        Find the majority element in the list.
        
        The majority element is the element that appears more than ⌊n/2⌋ times.
        Using Counter to count frequencies and returning the most common element.
        """
        # Count occurrences of each element
        counts = Counter(nums)
        # Return the element with the highest frequency
        return counts.most_common(1)[0][0]