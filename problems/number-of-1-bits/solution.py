class Solution:
    def hammingWeight(self, n: int) -> int:
        # Brian Kernighan's algorithm: clear the least significant set bit
        count = 0
        while n:
            n &= n - 1
            count += 1
        return count