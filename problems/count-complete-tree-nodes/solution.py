class Solution:
    def countNodes(self, root):
        if not root:
            return 0
        def heights(node):
            lh, rh = 0, 0
            while node:
                lh += 1
                node = node.left
            node = root
            while node:
                rh += 1
                node = node.right
            return lh, rh
        lh, rh = heights(root)
        if lh == rh:
            return (1 << lh) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)