class Solution:


    def numIslands(self, grid: List[List[str]]) -> int:
        
        def dfs(x, y):
            if not 0 <= x < len(grid): 
                return 
            if not 0 <= y < len(grid[0]): 
                return 
            
            if grid[x][y] != '1':
                return 

            grid[x][y] = '-1'
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for (next_x, next_y) in dirs: 
                dfs(x + next_x, y + next_y)
            
        count = 0
        rows, cols = len(grid), len(grid[0])
        for i in range(rows):
            for j in range(cols): 
                if grid[i][j] == '1': 
                    count += 1
                    dfs(i, j)
        return count