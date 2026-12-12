class Solution:def lengthOfLastWord(self, s: str) -> int:
    return len(s.rstrip().split(' ')[-1]) if s.strip() else 0