# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self, preorder, inorder, start, end):
        if start > end:
            return None

        root_val = preorder[self.idx]

        i = start

        while i <= end:
            if inorder[i] == root_val:
                break
            i += 1

        self.idx += 1

        root = TreeNode(root_val)

        root.left = self.solve(preorder, inorder, start, i - 1)
        root.right = self.solve(preorder, inorder, i + 1, end)

        return root

    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        self.idx = 0
        n = len(inorder)

        return self.solve(preorder, inorder, 0, n - 1)