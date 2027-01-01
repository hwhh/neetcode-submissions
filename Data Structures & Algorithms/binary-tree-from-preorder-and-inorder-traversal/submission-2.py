# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    # preorder = [1,2,3,4] root -> lst -> rst
    # inorder = [2,1,3,4]  lst -> root -> rst
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indexes = {val: i for i, val in enumerate(inorder)}
        p = 0

        def dfs(lo, hi):
            nonlocal p

            if lo > hi:
                return None

            root = TreeNode(preorder[p])
            p += 1

            mid = indexes[root.val]

            root.left = dfs(lo, mid - 1)
            root.right = dfs(mid + 1, hi)

            return root

        return dfs(0, len(inorder) - 1)

        

