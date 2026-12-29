# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def delNodes(self, root: Optional[TreeNode], to_delete: List[int]) -> List[TreeNode]:

        uni=set(to_delete)

        res=[]

        def solve(root):
            if root is None:
                return None
            
            root.left=solve(root.left)
            root.right=solve(root.right)

            if root.val in uni:
                if root.left:
                    res.append(root.left)
                if root.right:
                    res.append(root.right)
                
                return None

            
            return root
        root=solve(root)

        if root:
            res.append(root)
        
        return res
        