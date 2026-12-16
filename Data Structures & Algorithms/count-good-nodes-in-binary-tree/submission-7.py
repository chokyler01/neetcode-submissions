# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good = 0

        def dfs(curr: TreeNode, maxVal: int):
            nonlocal good
            if curr.val >= maxVal:
                good += 1
            if maxVal < curr.val:
                maxVal = curr.val
            if curr.left:
                dfs(curr.left, maxVal)
            if curr.right:
                dfs(curr.right, maxVal)
        
        dfs(root, root.val)

        return good