# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #edge case/base case ; if root is none
        if root is None: 
            return 0 
        leftdepth =self.maxDepth(root.left)
        rightdepth = self.maxDepth(root.right)

        if leftdepth> rightdepth: 
            return 1+leftdepth 
        else: 
            return 1+ rightdepth
        