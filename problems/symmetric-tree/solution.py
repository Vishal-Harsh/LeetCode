class Solution:
    def isSymmetric(self, root) -> bool:
        def mirror(l, r):
            if not l and not r:
                return True
            if not l or not r or l.val != r.val:
                return False
            return mirror(l.left, r.right) and mirror(l.right, r.left)
        
        return not root or mirror(root.left, root.right)