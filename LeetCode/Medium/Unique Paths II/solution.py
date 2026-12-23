class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        @cache
        def paths(i,j):
            

            
            if i<0 or j<0:
                return 0

            if obstacleGrid[i][j]==1:
                return 0
            
            if i==0 and j==0:
                return 1
            a=paths(i,j-1)
            b=paths(i-1,j)
            
            return a+b
        return paths(m-1,n-1)
        