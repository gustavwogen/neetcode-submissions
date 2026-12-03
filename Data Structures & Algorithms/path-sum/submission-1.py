# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False

        stack = [(root, root.val)]
        while stack:
            node, cur_sum = stack.pop()
            if node.left is None and node.right is None:
                if cur_sum == targetSum:
                    return True

            if node.right:
                stack.append((node.right, cur_sum + node.right.val))
            if node.left:
                stack.append((node.left, cur_sum + node.left.val))

        return False