# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if not root: 
            return []
        
        ans = []
        queue = deque([root])
        while len(queue):
            size = len(queue)
            while size: 
                node = queue.popleft()
                if node.left: 
                    queue.append(node.left)
                if node.right: 
                    queue.append(node.right)

                if size == 1: 
                    ans.append(node.val)
                size -= 1

        return ans