class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent=[]

        for i in range(n):
            parent.append(i)
        
        def find(x):
            while x!=parent[x]:
                parent[x]=parent[parent[x]]
                x=parent[x]
            
            return x

        ans=[]
        for a,b in requests:
            na=find(a)
            nb=find(b)
            flag=True

            for x,y in restrictions:
                nx=find(x)
                ny=find(y)


                if (na==nx and nb==ny) or (na==ny and nb==nx):

                    flag=False
                    break
        
            if flag:
                parent[nb]=na
            ans.append(flag)
            
        return ans