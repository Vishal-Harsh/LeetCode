from typing import List

class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        def is_self_dividing(n: int) -> bool:
            x = n
            while x:
                d = x % 10
                if d == 0 or n % d != 0:
                    return False
                x //= 10
            return True
        return [i for i in range(left, right + 1) if is_self_dividing(i)]