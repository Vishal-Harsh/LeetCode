from typing import List
from collections import defaultdict

class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        losses = defaultdict(int)
        for w, l in matches:
            losses[w]  # ensure winner tracked
            losses[l] += 1
        zero = sorted(k for k in losses if losses[k] == 0)
        one = sorted(k for k in losses if losses[k] == 1)
        return [zero, one]