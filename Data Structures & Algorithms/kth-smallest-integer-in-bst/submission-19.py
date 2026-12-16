# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        c = 0
        ans = None

        def counter(self, curr: Optional[TreeNode], k: int):
            nonlocal c
            nonlocal ans

            if curr.left:
                counter(self, curr.left, k)
            c += 1

            if ans is not None:
                return None

            if c == k:
                ans = curr.val
            
            if curr.right:
                counter(self, curr.right, k)  

            return None

        counter(self, root, k)

        return ans

            

