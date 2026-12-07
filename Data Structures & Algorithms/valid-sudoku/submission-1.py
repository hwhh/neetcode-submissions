class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            rows, cols, sq = set(), set(), set()
            for j in range(9):
                x = (j // 3) + ((i // 3) * 3)
                y = (j % 3) + ((i % 3) * 3)

                if board[i][j] != "." and board[i][j] in rows:
                    return False
                if board[j][i] != "." and board[j][i] in cols:
                    return False
                if board[x][y] != "." and board[x][y] in sq:
                    return False

                else:
                    rows.add(board[i][j])
                    cols.add(board[j][i]) 
                    sq.add(board[x][y]) 
        return True
                


