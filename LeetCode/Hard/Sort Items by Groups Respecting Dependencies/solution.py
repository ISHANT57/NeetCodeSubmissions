class Solution(object):
    from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        itemGraph = [[] for i in range(n)]
        groupGraph = [[] for i in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for j in beforeItems[i]:

                itemGraph[j].append(i)
                itemIndegree[i] += 1

                if group[i] != group[j]:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topo(graph, indegree):
            q = deque()
            ans = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            while q:
                u = q.popleft()
                ans.append(u)

                for v in graph[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        q.append(v)

            if len(ans) != len(indegree):
                return []

            return ans

        itemOrder = topo(itemGraph, itemIndegree)
        groupOrder = topo(groupGraph, groupIndegree)

        if len(itemOrder) != n or len(groupOrder) != m:
            return []

        d = {}

        for i in itemOrder:
            g = group[i]

            if g not in d:
                d[g] = []

            d[g].append(i)

        ans = []

        for g in groupOrder:
            if g in d:
                ans.extend(d[g])

        return ans