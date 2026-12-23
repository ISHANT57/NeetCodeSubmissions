class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def paths(i,j):
            
            if i==0 and j==0:
                return 1
            
            if i<0 or j<0:
                return 0
            
            a=paths(i,j-1)
            b=paths(i-1,j)
            
            return a+b
        return paths(m-1,n-1)
        