class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        chars = list(s)
        i, j = 0, len(chars) - 1
        while i < j:
            # Move i forward until vowel found
            while i < j and chars[i] not in vowels:
                i += 1
            # Move j backward until vowel found
            while i < j and chars[j] not in vowels:
                j -= 1
            # Swap if both are vowels (condition i < j ensures distinct positions)
            if i < j:
                chars[i], chars[j] = chars[j], chars[i]
            i += 1
            j -= 1
        return ''.join(chars)