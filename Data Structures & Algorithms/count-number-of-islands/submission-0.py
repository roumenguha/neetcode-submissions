class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        
        def dfs(r, c):
            nonlocal grid

            if not (0 <= r < m and 0 <= c < n):
                return
            
            if grid[r][c] == '1':
                grid[r][c] = '0'

                for dr, dc in dirs:
                    x, y = r + dr, c + dc
                    dfs(x, y)
            return

        num_islands = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '1':
                    num_islands += 1
                    dfs(r, c)

        return num_islands