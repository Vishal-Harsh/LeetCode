class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        
        # Iterative DFS using stack: process node, push right then left
        if not root:
            return []
        
        stack = [root]
        while stack:
            node = stack.pop()
            result.append(node.val)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
                # Left is pushed after right so it's visited first
                
        return result