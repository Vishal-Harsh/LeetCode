from typing import List

class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        def is_self_dividing(n: int) -> bool:
            while n > 0:
                d = n % 10
                if d == 0 or n % d != 0:
                    return False
                n //= 10
            return True
        return [x for x in range(left, right + 1) if is_self_dividing(x)]