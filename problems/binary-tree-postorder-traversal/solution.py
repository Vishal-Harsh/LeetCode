class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # Iterative postorder using two stacks or one stack + prev pointer
        # Left->Root->Right reversed gives Right->Root->Left, reverse of that is Left->Right->Root (postorder)
        # Use stack: push root, pop, append, then push right, left (so left is processed first in reverse)
        if not root:
            return []
        stack, result = [root], []
        while stack:
            node = stack.pop()
            result.append(node.val)
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return result[::-1]