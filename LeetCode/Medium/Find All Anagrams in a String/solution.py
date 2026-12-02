class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """

        dict1={}
        for i in p:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        
        freq={}
        ans=[]
        i=0
        for j in range(len(s)):
            if s[j] in freq:
                freq[s[j]]+=1
            else:
                freq[s[j]]=1
            

            if j-i+1==len(p):
                if freq==dict1:
                    ans.append(i)

                freq[s[i]]-=1

                if freq[s[i]]==0:
                    del freq[s[i]]
            
                i+=1
        return ans

        