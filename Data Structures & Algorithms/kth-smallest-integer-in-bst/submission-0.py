# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        remaining = k
        ans = 0

        def dfs(node):
            nonlocal remaining, ans
            if not node:
                return 0

            left = dfs(node.left)
            remaining -= 1
            if remaining == 0 : 
                ans = node.val
                return node.val
           
            right = dfs(node.right)
           
            

            return 0
        dfs(root)
        return ans