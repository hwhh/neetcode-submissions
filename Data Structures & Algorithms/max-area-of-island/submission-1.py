class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        def dfs(x, y):
            if not 0 <= x < len(grid): 
                return 0
            if not 0 <= y < len(grid[0]): 
                return 0
            
            if grid[x][y] != 1:
                return 0

            grid[x][y] = -1
            count = 1
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for (next_x, next_y) in dirs: 
                count += dfs(x + next_x, y + next_y)
            return count
            
        best = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])): 
                if grid[i][j] == 1: 
                    count = dfs(i, j)
                    best = max(best, count)
                    
        return best