class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        curr=[]
        res=[]

        def solve(start,remain):

            if remain==0:
                res.append(curr[:])
                return 
            
            if remain<0:
                return 
            

            for i in range(start,len(candidates)):
                curr.append(candidates[i])
                solve(i,remain-candidates[i])
                curr.pop()
        
        solve(0,target)
        return res
        