# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []
        curr = []

        def solve(root, total):
            if root is None:
                return

            total += root.val
            curr.append(root.val)

            if root.left is None and root.right is None:
                if total == targetSum:
                    res.append(curr[:])

            solve(root.left, total)
            solve(root.right, total)

            curr.pop()

        solve(root, 0)

        return res
        