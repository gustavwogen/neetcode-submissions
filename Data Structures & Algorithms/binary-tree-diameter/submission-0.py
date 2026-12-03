# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        # dia = left height + right height
        def diameter(root):
            if not root:
                return 0
            nonlocal res
            left = diameter(root.left)
            right = diameter(root.right)
            dia = left + right
            if dia > res:
                res = dia
            return 1 + max(left, right)
        
        diameter(root)

        return res

    def height(self, root):
        if not root:
            return 0
        left = self.height(root.left)
        right = self.height(root.right)
        return 1 + max(left, right)
            