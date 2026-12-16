# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        res = True
        
        def dfs(curr: Optional[TreeNode]) -> int:
            nonlocal res
            if not curr:
                return 0
            
            lh = dfs(curr.left)
            rh = dfs(curr.right)
            
            # 1. Check if current node is unbalanced
            if abs(lh - rh) > 1:
                res = False
                
            # 2. Always return the integer height to the parent node
            return 1 + max(lh, rh)
            
        dfs(root)
        return res