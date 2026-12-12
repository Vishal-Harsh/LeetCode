class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            # If same as top of stack, remove the duplicate
            if stack and stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)