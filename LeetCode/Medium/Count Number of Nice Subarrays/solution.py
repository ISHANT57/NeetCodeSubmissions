class Solution:

    def atmost(self,nums,k):
        
        if k<0:
            return 0

        i=0
        res=0
        oddcount=0

        for j in range(len(nums)):
            if nums[j]%2!=0:
                oddcount+=1


            while oddcount>k:
                if nums[i]%2!=0:
                    oddcount-=1

                i+=1
            res+=j-i+1

        return res

    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        
        return self.atmost(nums,k)-self.atmost(nums,k-1)
        