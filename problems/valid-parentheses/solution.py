class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching = {')': '(', '}': '{', ']': '['}
        
        for ch in s:
            if ch in '({[':
                stack.append(ch)
            elif not stack or stack.pop() != matching[ch]:
                return False
        
        return not stack