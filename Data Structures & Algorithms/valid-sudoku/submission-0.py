class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)): 
            seen_r, seen_c, seen_b = set(), set(), set()
            for j in range(len(board)):
                row = board[i][j]
                col = board[j][i]
                box = board[(j // 3) + ((i // 3) * 3)][(j % 3) + ((i % 3) * 3)]

                if row.isnumeric() and row in seen_r: 
                    return False
                if col.isnumeric() and col in seen_c: 
                    return False
                if box.isnumeric() and box in seen_b: 
                    return False
                
                seen_r.add(row)
                seen_c.add(col)
                seen_b.add(box)
        return True
                