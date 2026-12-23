class Solution:
    # def unique(self,s):
    #     return len(set(s))

    def appealSum(self, s: str) -> int:


    #     n = len(s)
    #     res = []

    #     for i in range(n):
    #         for j in range(i, n):
    #             res.append(s[i:j+1])

    #     count=0

    #     for i in res:
    #         count+=self.unique(i)

    #     return count
        # n=len(s)
        # ans=0
        # for i in range(n):
        #     res=set()
        #     for j in range(i,n):
        #         res.add(s[j])
        #         ans+=len(res)
        
        # return ans
        last = {}
        ans = 0
        curr = 0

        for i in range(len(s)):
            ch = s[i]

            if ch not in last:
                last[ch] = -1

            curr += i - last[ch]
            ans += curr

            last[ch] = i

        return ans

        
    
        