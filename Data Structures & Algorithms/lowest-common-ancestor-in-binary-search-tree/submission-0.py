# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    
        def build_path(node, v):
            path = []
            while node is not None:
                path.append(node)
                if node.val == v: 
                    break
                if node.val > v: 
                    node = node.left
                elif node.val < v:
                    node = node.right
            return path
            
        
        p_path = build_path(root, p.val)
        q_path = build_path(root, q.val)
        p_i, q_i = len(p_path) - 1, len(q_path) - 1

        while p_i >= 0 and q_i >= 0:
            if p_path[p_i] == q_path[q_i]: 
                return p_path[p_i]
            
            if p_i > q_i:
                p_i -= 1
            elif p_i < q_i:
                q_i -= 1
            else:
                p_i, q_i = p_i - 1, q_i - 1
        
        
            