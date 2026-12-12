class Solution:
    def largestInteger(self, n: int, s: int) -> str:
        if s > 9 * n or s < 1:
            return "-1"
        return "9" * (s // 9) + str(s % 9) + "0" * (n - s // 9 - (1 if s % 9 else 0))