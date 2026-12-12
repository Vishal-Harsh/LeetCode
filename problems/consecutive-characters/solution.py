class Solution:
    def maxPower(self, s: str) -> int:
        max_power = 1
        curr_max = 1
        for i in range(1, len(s)):
            curr_max = curr_max + 1 if s[i] == s[i-1] else 1
            max_power = max(max_power, curr_max)
        return max_power