# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxsum = -float('inf')

        def path(node):
            nonlocal maxsum
            
            if not node:
                return 0

            left = max(path(node.left), 0)
            right = max(path(node.right), 0)

            cursum = node.val + left + right

            maxsum = max(maxsum, cursum)
            
            return node.val + max(left, right)
        
        path(root)
        return maxsum

