# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        def solve(root, total):
            if root is None:
                return False

            total += root.val

            if root.left is None and root.right is None:
                return total == targetSum

            l = solve(root.left, total)
            r = solve(root.right, total)

            return l or r

        return solve(root, 0)
        