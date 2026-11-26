# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root:
            return False
        
        return self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot) or self.isSameTree(root, subRoot)

    
    def isSameTree(self, root, subRoot):
        if not root and not subRoot:
            return True 
        elif not root and subRoot:
            return False
        elif root and not subRoot:
            return False 
        

        return self.isSameTree(root.right, subRoot.right) and self.isSameTree(root.left, subRoot.left) and root.val == subRoot.val
        