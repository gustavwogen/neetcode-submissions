# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode], lower=None, higher=None) -> bool:
        if not root:
            return True
        if lower is None:
            lower = float("-inf")
        if higher is None:
            higher = float("inf")
        if not lower < root.val < higher:
            return False
        return self.isValidBST(root.left, lower, root.val) and self.isValidBST(
            root.right, root.val, higher
        )