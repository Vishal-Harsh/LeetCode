class Solution:
    def isPalindrome(self, s: str) -> bool:
        """
        Check if a string is a valid palindrome.
        Valid palindrome ignores non-alphanumeric characters and case.
        """
        left = 0
        right = len(s) - 1
        
        while left < right:
            # Skip non-alphanumeric characters from the left
            while left <= right and not s[left].isalnum():
                left += 1
            # Skip non-alphanumeric characters from the right
            while left <= right and not s[right].isalnum():
                right -= 1
            
            if left >= right:
                break
            
            # Compare characters (case-insensitive)
            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1
        
        return True