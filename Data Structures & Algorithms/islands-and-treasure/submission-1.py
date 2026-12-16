from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        queue = deque()
        rows, cols = len(grid), len(grid[0])
        INF = 2147483647

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    queue.append((i, j))

        depth = 0
        while queue:
            count = len(queue)
            for _ in range(count):
                x, y = queue.popleft()

                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nx, ny = x + dx, y + dy

                    if (0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == INF):
                        grid[nx][ny] = depth + 1
                        queue.append((nx, ny))

            depth += 1

            
            
            
