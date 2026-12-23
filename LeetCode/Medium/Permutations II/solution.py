class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        curr=[]
        res=[]
        used=[False]*(len(nums))
        nums.sort()
        
        def solve():
            if len(curr)==len(nums):
                res.append(curr[:])
                return 
            for i in range(len(nums)):
                if used[i]:
                    continue
                
                if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                    continue

                curr.append(nums[i])
                used[i]=True
                solve()
                
                curr.pop()
                used[i]=False
        
        solve()

            
        return res
        