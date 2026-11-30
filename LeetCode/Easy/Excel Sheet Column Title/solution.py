class Solution(object):
    def convertToTitle(self, columnNumber):
        """
        :type columnNumber: int
        :rtype: str
        """
        n=columnNumber
        
        ans=""
        
        while n:
            n=n-1
            ans=chr(ord("A")+n%26)+ans
            n=n//26
              
        return ans
        