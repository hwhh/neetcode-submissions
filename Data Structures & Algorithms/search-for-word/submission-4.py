class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        
        def dfs(i, j, k, seen):
            # Out of bounds or already used or mismatch
            if (
                i < 0 or i >= rows or
                j < 0 or j >= cols or
                (i, j) in seen or
                board[i][j] != word[k]
            ):
                return False
            
            # Found full word
            if k == len(word) - 1:
                return True
            
            seen.add((i, j))
            res = (
                dfs(i + 1, j, k + 1, seen) or
                dfs(i - 1, j, k + 1, seen) or
                dfs(i, j + 1, k + 1, seen) or
                dfs(i, j - 1, k + 1, seen)
            )
            seen.remove((i, j))  # backtrack
            return res

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == word[0] and dfs(i, j, 0, set()):
                    return True
        return False