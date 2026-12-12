class Solution:
    def romanToInt(self, s: str) -> int:
        values = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total = sum(
            -values[s[i]] if i < len(s) - 1 and values[s[i]] < values[s[i + 1]] else values[s[i]]
            for i in range(len(s))
        )
        return total