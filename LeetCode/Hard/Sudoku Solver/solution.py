class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:

        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        empty = []

     
        for i in range(9):
            for j in range(9):

                b = (i // 3) * 3 + j // 3

                if board[i][j] == ".":
                    empty.append((i, j))
                else:
                    d = board[i][j]

                    rows[i].add(d)
                    cols[j].add(d)
                    boxes[b].add(d)

        def solve(idx):

            if idx == len(empty):
                return True

            i, j = empty[idx]
            b = (i // 3) * 3 + j // 3

            for d in "123456789":

                if d in rows[i] or d in cols[j] or d in boxes[b]:
                    continue

                board[i][j] = d
                rows[i].add(d)
                cols[j].add(d)
                boxes[b].add(d)

           
                if solve(idx + 1):
                    return True

                board[i][j] = "."
                rows[i].remove(d)
                cols[j].remove(d)
                boxes[b].remove(d)

            return False

        solve(0)