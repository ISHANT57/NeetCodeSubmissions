from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i, j, d):
            if i == n and j == m:
                return d == 0

            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, n):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, d + num):
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, m):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, d - num):
                        return True

            if d > 0 and j < m and s2[j].isalpha():
                return dfs(i, j + 1, d - 1)

            if d < 0 and i < n and s1[i].isalpha():
                return dfs(i + 1, j, d + 1)

            if d == 0 and i < n and j < m:
                if s1[i].isalpha() and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)