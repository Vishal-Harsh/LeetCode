class Solution:
    def addDigits(self, num: int) -> int:
        # Mathematical approach: digital root = 1 + (num - 1) % 9 if num > 0 else 0
        return 1 + (num - 1) % 9 if num else 0