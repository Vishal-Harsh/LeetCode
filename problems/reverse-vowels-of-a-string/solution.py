class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        a, b = list(s), len(s) - 1
        i = 0
        while i < b:
            while i < b and a[i] not in vowels:
                i += 1
            while i < b and a[b] not in vowels:
                b -= 1
            if i < b:
                a[i], a[b] = a[b], a[i]
                i += 1
                b -= 1
        return ''.join(a)