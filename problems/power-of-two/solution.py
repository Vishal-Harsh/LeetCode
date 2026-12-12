class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # n & (n-1) removes lowest set bit. Pwr of 2 has exactly one bit.
        return n > 0 and (n & (n - 1)) == 0