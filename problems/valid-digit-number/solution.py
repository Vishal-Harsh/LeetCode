class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        s = str(n)
        return s != str(x) and str(x) in s