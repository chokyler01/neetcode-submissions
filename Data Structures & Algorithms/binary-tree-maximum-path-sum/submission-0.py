# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = root.val

        def dfs(node):
            nonlocal res
            if not node:
                return 0

            # Best straight-down path from left and right (ignore negative sums)
            left_max = max(dfs(node.left), 0)
            right_max = max(dfs(node.right), 0)

            # 1. Check the path that splits (peaks) at this node
            res = max(res, node.val + left_max + right_max)

            # 2. Return the best single branch up to the parent
            return node.val + max(left_max, right_max)

        dfs(root)
        return res