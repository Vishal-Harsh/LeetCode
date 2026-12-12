from typing import List

class Solution:
    def finalValueAfterOperations(self, operations: List[str]) -> int:
        # Each op either increments or decrements by 1
        return sum(1 if 'X' in op else -1 for op in operations)