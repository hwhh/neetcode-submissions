# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    
        def dfs(n1, n2):
            if not n1 or not n2:
                return n1 == n2
            
            if n1.val != n2.val: 
                return False

            return dfs(n1.left, n2.left) and dfs(n1.right, n2.right)

        if not root: 
            return False
        
        if not subRoot: 
            return True
    
        return dfs(root, subRoot) or \
               self.isSubtree(root.left, subRoot) or \
               self.isSubtree(root.right, subRoot) 