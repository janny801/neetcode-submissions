# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        #edge case ; if tree or current subtree is empty then there are no children to swap so return none 
        if root is None: 
            return None

        origleft = root.left
        root.left = root.right
        root.right = origleft

        #move recursion into the left subtree to invert its descendants
        self.invertTree(root.left)

        #move recursion into right subtree to invert its descendants
        self.invertTree(root.right)

        return root
        