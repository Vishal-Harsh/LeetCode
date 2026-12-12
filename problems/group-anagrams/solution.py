from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        Group anagrams together using sorted character keys.
        
        Approach: For each string, sort its characters to create a canonical key.
        All anagrams will have the same sorted key, allowing us to group them using a hash map.
        """
        anagrams = defaultdict(list)
        
        for s in strs:
            # Create a canonical key by sorting the characters of the string
            key = ''.join(sorted(s))
            anagrams[key].append(s)
        
        return list(anagrams.values())