class Solution(object):
    def findOrder(self, n, p):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        indegree=[0]*(n)
        ans=[]
        graph=[[] for i in range(n)]
        for a,b in p:
            graph[b].append(a)
            indegree[a] += 1
        
        queue=deque()
        for i in range(n):
            if indegree[i]==0:
                queue.append(i)
        
        while queue:
            u=queue.popleft()
            ans.append(u)
            
            for v in graph[u]:
                indegree[v]-=1
                
                if indegree[v]==0:
                    queue.append(v)
        
        for i in range(n):
            if indegree[i]>0:
                return []
        return ans
            
        