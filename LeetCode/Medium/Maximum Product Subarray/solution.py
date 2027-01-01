class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res=maxi=mini=nums[0]

        for num in nums[1:]:
            temp=maxi

            maxi=max(num,maxi*num,mini*num)
            mini=min(num,temp*num,mini*num)

            res=max(maxi,res)

        return res

        