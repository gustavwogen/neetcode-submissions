# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        k_smallest = None
        def finder(root):
            nonlocal k
            nonlocal k_smallest
            if k <= 0:
                return
            if k_smallest is not None:
                return
            if root.left:
                finder(root.left)
            k -= 1
            if k == 0:
                k_smallest = root.val
                return
            if root.right:
                finder(root.right)
        finder(root)
        
        return k_smallest