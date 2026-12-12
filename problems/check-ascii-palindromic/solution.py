class Solution:
    def isPalindromic(self, s: str) -> bool:
        # Encode ASCII string to its binary representation
        bin_str = ''.join(f'{ord(c):08b}' for c in s)
        return bin_str == bin_str[::-1]