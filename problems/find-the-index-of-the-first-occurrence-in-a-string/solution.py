class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # If needle is empty, return 0 by convention
        if not needle:
            return 0
        return haystack.find(needle)