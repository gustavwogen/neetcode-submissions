class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idxs = {val: idx for idx, val in enumerate(inorder)}
        pre_idx = 0
        def builder(left, right):
            nonlocal pre_idx
            if left > right:
                return None
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)
            mid = idxs[root_val]
            root.left = builder(left, mid-1)
            root.right = builder(mid+1, right)
            return root
        return builder(0, len(inorder)-1)