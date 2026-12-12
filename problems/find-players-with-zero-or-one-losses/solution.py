from typing import List
from collections import defaultdict

class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        loss = defaultdict(int)
        for winner, loser in matches:
            if winner not in loss:
                loss[winner]  # Ensure winner exists in dict
            loss[loser] += 1
        
        zero_loss = sorted([k for k, v in loss.items() if v == 0])
        one_loss = sorted([k for k, v in loss.items() if v == 1])
        return [zero_loss, one_loss]