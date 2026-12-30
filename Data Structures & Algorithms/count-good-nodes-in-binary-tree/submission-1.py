# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        
        def dfs(node, curr_max):
            # nonlocal count
            count = 0
            if node is None:
                return 0
            if node.val >= curr_max: 
                curr_max = node.val
                count += 1
            return dfs(node.left, curr_max) + dfs(node.right, curr_max) + count
        
        return dfs(root, float('-inf'))
        # return count
        
        