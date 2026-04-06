# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    
    def isSametree(self, n1, n2):
        if not n1 and not n2:
            return True
        if n1 and n2 and n1.val == n2.val:
            return (self.isSametree(n1.left, n2.left) and 
            self.isSametree(n1.right, n2.right))
        
        return False
    
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not subRoot: return True
        if not root: return False
        
        if self.isSametree(root, subRoot):
            return True
        else:
            left = self.isSubtree(root.left, subRoot)
            right = self.isSubtree(root.right, subRoot)

            return left or right