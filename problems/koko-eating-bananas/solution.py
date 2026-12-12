class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def calculate(piles, k):
            return sum((p + k - 1) // k for p in piles)
        l, r = 1, max(piles)
        while l < r:
            m = l + (r - l) // 2
            if calculate(piles, m) <= h:
                r = m
            else:
                l = m + 1
        return l