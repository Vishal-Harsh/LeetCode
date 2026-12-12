from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zero = 0
        for val in nums:
            if val == 0:
                zero += 1
            else:
                prod *= val

        res = []
        for val in nums:
            if zero > 1:
                res.append(0)
            elif zero == 1:
                res.append(prod if val == 0 else 0)
            else:
                res.append(prod // val)
        return res