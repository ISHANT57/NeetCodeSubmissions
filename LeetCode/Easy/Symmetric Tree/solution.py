class Solution:
    def isSymmetric(self, root):

        def solve(p, q):
            if not p and not q:
                return True

            if not p or not q:
                return False

            if p.val != q.val:
                return False

            return (solve(p.left, q.right) and
                    solve(p.right, q.left))

        if not root:
            return True

        return solve(root.left, root.right)