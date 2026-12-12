class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        # Initialize first two Fibonacci numbers
        f0, f1 = 0, 1
        
        # Iterate through Fibonacci triplets (F(k), F(k+1), F(k+2))
        while f0 + f1 + (f0 + f1) <= n:
            f2 = f0 + f1
            total = f0 + f1 + f2
            if total == n:
                return True
            if total > n:
                return False
            # Slide the window: next triplet is (F(k+1), F(k+2), F(k+3))
            f0, f1 = f1, f2
        
        return False