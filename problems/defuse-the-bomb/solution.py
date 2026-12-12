from typing import List

class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        result = [0] * n
        if k == 0:
            return result
        total = sum(code[1:abs(k)+1]) if k > 0 else sum(code[-abs(k):])
        start = 0 if k > 0 else n - abs(k)
        end = abs(k) if k > 0 else n
        for i in range(n):
            result[i] = total
            total -= code[start % n]
            total += code[end % n]
            start += 1
            end += 1
        return result