import collections

class Solution:
    def maxFreqSum(self, s: str) -> int:
        vowels = set('aeiou')
        counts = collections.Counter(s)
        max_vowel = max((counts[ch] for ch in vowels), default=0)
        max_consonant = max((count for ch, count in counts.items() if ch not in vowels), default=0)
        return max_vowel + max_consonant