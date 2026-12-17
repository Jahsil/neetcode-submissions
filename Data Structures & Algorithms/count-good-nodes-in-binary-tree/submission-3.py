# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 0

        def dfs(node, curr):
            nonlocal ans
            if not node: 
                return 

            if node.val >= curr:
                curr = node.val
                ans += 1 
            if node.left: 
                left = dfs(node.left ,curr)    
            if node.right: 
                right = dfs(node.right,curr )
           

            return 

        dfs(root, -100)
      
        return ans    



        