class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
       
        f0, f1 = 0, 1
        while f0 + f1 + (f0 + f1) <= n:
            f2 = f0 + f1
            total = f0 + f1 + f2
            if total == n:
                return True
            if total > n:
                return False
            f0, f1 = f1, f2
        
        return False
