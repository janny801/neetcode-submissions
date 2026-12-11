# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #edge case /base case; if root is none
        if root is None: 
            return None
        
        currleft = root.left
        root.left = root.right
        root.right = currleft

        #recurse on descendants of both left and right subtrees to invert them 
        self.invertTree(root.left) 
        self.invertTree(root.right) 

        return root
        