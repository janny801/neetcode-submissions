# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None: 
            return 0 
        leftdepth = self.maxDepth(root.left)
        rightdepth = self.maxDepth(root.right) 

        #choose the deeper subtree and add 1 for the current root node
        if leftdepth> rightdepth: 
            return 1+ leftdepth
        else: 
            return 1+rightdepth
        
        
        