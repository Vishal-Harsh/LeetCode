class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        a, b = list(s), len(s) - 1
        i, j = 0, len(s) - 1
        while i < j:
            if not a[i].isalpha():
                i += 1
                continue
            if not a[j].isalpha():
                j -= 1
                continue
            a[i], a[j] = a[j], a[i]
            i, j = i + 1, j - 1
        return ''.join(a)