class Solution:
    def numberOfSteps(self, num: int) -> int:
        """
        Calculates the number of steps to reduce a number to zero.
        Steps:
        - If num is odd, subtract 1.
        - If num is even, divide by 2.
        """
        steps = 0
        while num > 0:
            if num & 1:  # Check if odd using bitwise AND
                num -= 1
            else:
                num >>= 1  # Right shift for division by 2
            steps += 1
        return steps