class Solution:
    def numberOfSteps(self, num: int) -> int:
        """
        Calculate the number of steps to reduce `num` to zero.
        
        If num is even, divide it by 2.
        If num is odd, subtract 1.
        Count each operation as one step.
        """
        steps = 0
        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps