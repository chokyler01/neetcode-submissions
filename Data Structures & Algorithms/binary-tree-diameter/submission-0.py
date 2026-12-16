# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(curr: Optional[TreeNode]) -> int:
            nonlocal res
            if not curr:
                return 0
            
            left_height = dfs(curr.left)
            right_height = dfs(curr.right)
            
            # Longest path curving through the current node
            res = max(res, left_height + right_height)
            
            # Return the height of the subtree rooted at curr
            return 1 + max(left_height, right_height)

        dfs(root)
        return res