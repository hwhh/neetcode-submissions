# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: 
            return []

        ans = []
        queue = deque([root])
        while len(queue): 
            size = len(queue)
            ans.append([])
            while size > 0: 
                node = queue.popleft()
                ans[-1].append(node.val)
                if node.left: 
                    queue.append(node.left)
                if node.right: 
                    queue.append(node.right)
                size -= 1
        return ans
