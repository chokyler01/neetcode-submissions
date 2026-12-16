# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(
        self, preorder: List[int], inorder: List[int]
    ) -> Optional[TreeNode]:
        pre_it = iter(preorder)
        in_idx = 0

        def dfs(limit):
            nonlocal in_idx
            if in_idx >= len(inorder) or inorder[in_idx] == limit:
                if in_idx < len(inorder) and inorder[in_idx] == limit:
                    in_idx += 1
                return None

            root = TreeNode(next(pre_it))
            root.left = dfs(root.val)
            root.right = dfs(limit)
            return root

        return dfs(float("inf"))