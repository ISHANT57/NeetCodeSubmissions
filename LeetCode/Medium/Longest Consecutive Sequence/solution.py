class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        count=0
        res=0
        uni=set(nums)
        for i in uni:      
            if i-1 not in uni:
                count=1
                
                while i+1 in uni:
                    count+=1
                    i+=1
                
                res=max(res,count)
                
            
            
            
        return res
        