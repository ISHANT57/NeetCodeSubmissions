class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        
        num=0
        sign=1
        i=0

        while i<len(s) and s[i]==" ":
            i+=1
        
        if i<len(s) and s[i] in"+-":
            if s[i]=="-":
                sign=-1
            else:
                sign=1
            
            i+=1
        
        for j in range(i,len(s)):
            if not "0"<=s[j]<="9":
                break
            
            digit=ord(s[j])-ord('0')
            num=num*10+digit

            if num>=2**31:
                if sign==-1:
                    return -2**31
                else:
                    return 2**31-1
        
        return num*sign