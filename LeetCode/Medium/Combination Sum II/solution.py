class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        curr=[]
        res=[]

        candidates.sort()
        def solve(start,remain):

            if remain==0:
                res.append(curr[:])
                return 
            
            
            

            for i in range(start,len(candidates)):
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>remain:
                    break
                curr.append(candidates[i])
                solve(i+1,remain-candidates[i])
                curr.pop()
        
        solve(0,target)
        return res
        
        