# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        arr = []
        def pre_order_traversal(node):
            nonlocal arr
            if node is None:
                return 
            
            pre_order_traversal(node.left)
            arr.append(node.val)
            pre_order_traversal(node.right)
        
        pre_order_traversal(root)
        print(arr)
        return arr[k - 1]


