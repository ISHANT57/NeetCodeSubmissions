class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack=[]

        n=len(s)

        res=""

        for i in range(n):
            if len(stack)==0 or stack[-1]!=s[i]:
                stack.append(s[i])
            else:
                stack.pop()
        
        while(len(stack)!=0):
            res+=stack[-1]
            stack.pop()
        

        return res[::-1]



        