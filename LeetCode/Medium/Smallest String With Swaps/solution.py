class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n=len(s)
        parent=[]
        for i in range(n):
            parent.append(i)

        def find(x):
            while x!=parent[x]:
                parent[x]=parent[parent[x]]
                x=parent[x]
            
            return x
        
        for a,b in pairs:
            x=find(a)
            y=find(b)
            parent[x]=y

        d={}

        for i in range(len(s)):
            root = find(i)

            if root not in d:
                d[root] = []

            d[root].append(s[i])

        for key in d:
            d[key].sort(reverse=True)

        ans = []

        for i in range(len(s)):
            ans.append(d[find(i)].pop())

        return "".join(ans)

        
        




        