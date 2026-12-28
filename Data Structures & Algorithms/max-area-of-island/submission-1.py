class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        max_area = 0
        visited = defaultdict(int)

        def dfs(r, c, root=None, count=0):
            nonlocal grid, max_area, visited

            if not root:
                root = (r, c)

            if not (0 <= r < m and 0 <= c < n):
                return 0
            
            if grid[r][c] == 1:
                grid[r][c] = 0
                visited[root] += 1
                max_area = max(max_area, visited[root])

                for dr, dc in dirs:
                    x, y = r + dr, c + dc
                    dfs(x, y, root, visited[root])
            
            return 0
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
        
        return max_area