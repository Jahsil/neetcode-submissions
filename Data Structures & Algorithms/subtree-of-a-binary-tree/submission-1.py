# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        checkRoot = self.checkIfSubTreesAreEqual(root, subRoot)

        

        if checkRoot: 
            return True

        ans = False 
        def dfs(root, subRoot):
            nonlocal ans
            if not root:
                return False

            left = dfs(root.left, subRoot)
            right = dfs(root.right, subRoot)

            leftSubtree = self.checkIfSubTreesAreEqual(root.left, subRoot)
            rightSubtree = self.checkIfSubTreesAreEqual(root.right, subRoot)
            if leftSubtree or rightSubtree:
                ans = True 
       
         
            return leftSubtree and rightSubtree

            
        dfs(root, subRoot)
        return ans

        
    def checkIfSubTreesAreEqual(self, p, q):
        if not p and not q: 
            return True 

        if p and q and p.val == q.val:
            return self.checkIfSubTreesAreEqual(p.left, q.left) and self.checkIfSubTreesAreEqual(p.right, q.right)

        else:
            return False