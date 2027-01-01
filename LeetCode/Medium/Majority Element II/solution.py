class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dict1={}
        n=len(nums)
        res=[]
        for i in nums:
            dict1[i]=dict1.get(i,0)+1

            if dict1[i]>n//3:
                if i not in res:

                    res.append(i)
        
        return res
        