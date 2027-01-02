class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        res=[]

        n=len(nums)

        for i in range(n-3):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for j in range(i+1,n-2):
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
            
                low=j+1
                high=n-1

                while low<high:
                    total=nums[i]+nums[j]+nums[low]+nums[high]

                    if total<target:
                        low+=1
                    
                    elif total>target:
                        high-=1
                    
                    else:
                        res.append([nums[i],nums[low],nums[high],nums[j]])
                        low+=1
                        high-=1

                        while low<high and nums[low]==nums[low-1]:
                            low+=1
                        
                        while low<high and nums[high]==nums[high+1]:
                            high-=1
        return res
        