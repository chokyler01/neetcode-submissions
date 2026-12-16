# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def invert(node):
                if not node:  # 1. Base case to stop at None
                    return
                
                tmp = node.left
                node.left = node.right
                node.right = tmp
                
                invert(node.left)   # 2. Pass node.left and node.right
                invert(node.right)

        invert(root)

        return root