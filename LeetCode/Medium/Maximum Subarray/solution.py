class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr=0
        maxi=-float("inf")

        for num in nums:
            curr=max(num,curr+num)
            maxi=max(curr,maxi)
        return maxi
        