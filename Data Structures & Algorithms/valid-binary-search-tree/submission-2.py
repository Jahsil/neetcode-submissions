# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # min, max, val
        ans = True 

        def dfs(node):
            if not node:
                return (float('inf'), float('-inf'), True)

            left = dfs(node.left)
            right = dfs(node.right)

            valid = left[2] and right[2]

            if left[1] >= node.val or right[0] <= node.val:
                valid = False

            minVal = min(left[0], right[0], node.val)
            maxVal = max(left[1], right[1], node.val)

            return (minVal, maxVal, valid)

        return dfs(root)[2]