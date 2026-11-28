# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        if not p and q or not q and p:
            return False
        print("here")
        def dfs(p, q):
            if not p or not q: 
                return True

            if p.val != q.val:
                return False
            if p.left and not q.left:
                return False

            if p.right and not q.right:
                return False

            if q.left and not p.left:
                return False

            if q.right and not p.right:
                return False
            
            
            left = dfs(p.left, q.left)
            right = dfs(p.right, q.right)


            return left and right

        return dfs(p,q )