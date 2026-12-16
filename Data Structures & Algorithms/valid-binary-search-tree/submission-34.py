# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = True

        def dfs(curr: Optional[TreeNode], minVal: int, maxVal: int):
            nonlocal res

            if not curr:
                return None

            if curr.left and (curr.left.val >= curr.val or curr.left.val <= minVal):
                res = False

            if curr.right and (curr.right.val <= curr.val or curr.right.val >= maxVal):
                res = False

            if res:
                dfs(curr.left, minVal, curr.val)
                dfs(curr.right, curr.val, maxVal)



        dfs(root, float('-inf'), float('inf'))
        
        return res
            