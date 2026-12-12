class Solution:
    def fib(self, n: int) -> int:
        # Base cases: fib(0) = 0, fib(1) = 1
        if n < 2:
            return n
        # Recursive case: sum of the two preceding Fibonacci numbers
        return self.fib(n - 1) + self.fib(n - 2)
