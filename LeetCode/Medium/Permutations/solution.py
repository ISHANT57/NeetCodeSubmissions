class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        curr=[]
        res=[]
        used=[False]*(len(nums))
        
        def solve():
            if len(curr)==len(nums):
                res.append(curr[:])
                return 
            for i in range(len(nums)):
                if used[i]:
                    continue
                curr.append(nums[i])
                used[i]=True
                solve()
                
                curr.pop()
                used[i]=False
        
        solve()

            
        return res
        