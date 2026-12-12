from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_cnt = 0
        product = 1
        for num in nums:
            if num == 0:
                zero_cnt += 1
            else:
                product *= num
        
        if zero_cnt > 1:
            return [0] * len(nums)
        elif zero_cnt == 1:
            return [product if num == 0 else 0 for num in nums]
        else:
            return [product // num for num in nums]