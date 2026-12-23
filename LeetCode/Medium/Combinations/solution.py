class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        
        res=[]
        curr=[]

        def solve(start):
            if len(curr)==k:

                res.append(curr[:])
                return 

            for i in range(start,n+1):
                curr.append(i)
                solve(i+1)
                curr.pop()
        
        solve(1)
        return res