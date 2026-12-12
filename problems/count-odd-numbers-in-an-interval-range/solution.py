class Solution:
    def countOdds(self, low: int, high: int) -> int:
        # Count of odd numbers in [0, n] is (n + 1) // 2
        return (high + 1) // 2 - low // 2