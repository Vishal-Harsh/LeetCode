class Solution:
    def minRotations(self, s: str) -> int:
        total = 0
        cur = 0
        for ch in s:
            digit = int(ch)
            diff = abs(cur - digit)
            total += min(diff, 10 - diff)
            cur = digit
        return total