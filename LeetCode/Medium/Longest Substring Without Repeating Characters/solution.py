class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        n=len(s)
        seen=set()
        longest=0
        i=0

        for j in range(n):
            while s[j] in seen:
                seen.remove(s[i])
                i+=1
            
            seen.add(s[j])
            longest=max(longest,j-i+1)
        
        return longest
        