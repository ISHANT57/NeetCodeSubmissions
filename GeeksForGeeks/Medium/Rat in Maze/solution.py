class Solution:
    def ratInMaze(self, maze: list[list[int]]) -> list[str]:
        n = len(maze)
        res = []
        curr = []

        def solve(i, j):

            # Invalid or blocked cell
            if i < 0 or j < 0 or i >= n or j >= n:
                return

            if maze[i][j] == 0:
                return

            # Destination reached
            if i == n - 1 and j == n - 1:
                res.append("".join(curr))
                return

            # Mark visited
            maze[i][j] = 0

            # Down
            curr.append("D")
            solve(i + 1, j)
            curr.pop()

            # Left
            curr.append("L")
            solve(i, j - 1)
            curr.pop()

            # Right
            curr.append("R")
            solve(i, j + 1)
            curr.pop()

            # Up
            curr.append("U")
            solve(i - 1, j)
            curr.pop()

            # Backtrack
            maze[i][j] = 1

        solve(0, 0)
        return res