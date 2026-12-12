from collections. Counter

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        """
        Check if any value appears at least twice in the array.
        
        Args:
            nums: List of integers to check for duplicates.
            
        Returns:
            True if any duplicate exists, False otherwise.
        """
        # Use a set for O(1) lookup/insert; stop early on first duplicate
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False