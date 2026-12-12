class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, x
        ans = 0
        while left <= right:
            mid = (left + right) // 2
            sq = mid * mid
            if sq == x:
                return mid
            if sq < x:
                ans = mid
                left = mid + 1
            else:
                right = mid - 1
        return ans