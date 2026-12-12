from collections import Counter
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        # Sort by frequency descending
        return [key for key, _ in sorted(freq.items(), key=lambda x: -x[1])[:k]]