class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(i, j, word, pointer, seen):
            if (i, j) in seen: 
                return False
            elif (not 0 <= i < len(board)) or (not 0 <= j < len(board[0])):
                return False
            elif pointer >= len(word) or board[i][j] != word[pointer]:
                return False
            elif pointer == len(word) - 1 and board[i][j] == word[pointer]: 
                return True
            else: 
                seen.add((i, j))
                if dfs(i - 1, j, word, pointer + 1, seen) or \
                    dfs(i + 1, j, word, pointer + 1, seen) or \
                    dfs(i, j - 1, word, pointer + 1, seen) or \
                    dfs(i, j + 1, word, pointer + 1, seen):
                    return True
                else:
                    seen.remove((i, j))
                    return False

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0] and dfs(i, j, word, 0, set()):
                    return True
        return False
                    
