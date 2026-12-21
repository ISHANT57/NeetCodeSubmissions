class Solution:
    def find(self, board, i, j, word, idx):
        if idx == len(word):
            return True

        if not (0 <= i < len(board) and 0 <= j < len(board[0])):
            return False

        if board[i][j] != word[idx]:
            return False

        temp = board[i][j]
        board[i][j] = "$"

        directions = [(0,1), (0,-1), (1,0), (-1,0)]

        for x, y in directions:
            if self.find(board, i+x, j+y, word, idx+1):
                board[i][j] = temp
                return True

        board[i][j] = temp
        return False

    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0] and self.find(board, i, j, word, 0):
                    return True

        return False