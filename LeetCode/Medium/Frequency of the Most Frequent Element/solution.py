class Solution(object):
    def maxFrequency(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # dict1={}

        # for i in nums:
        #     if i in dict1:
        #         dict1[i]+=1
        #     else:
        #         dict1[i]=1
        
        # return max(dict1)
        nums.sort()
        i=total=ans=0

        for j in range(len(nums)):
            total+=nums[j]

            while nums[j]*(j-i+1)-total>k:
                total-=nums[i]
                i+=1
            
            ans=max(ans,j-i+1)

        return ans

