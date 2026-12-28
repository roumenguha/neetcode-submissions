class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        start = (0, 0)
        target = (m - 1, n - 1)

        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        def dfs(curr, visited):
            if curr in visited:
                return 0
            if grid[curr[0]][curr[1]] == 1:
                return 0
            if curr == target:
                return 1

            visited.add(curr)
            count = 0
            for dr, dc in directions:
                r, c = curr[0] + dr, curr[1] + dc

                if not (0 <= r < m and 0 <= c < n):
                    continue
                if grid[r][c] == 1:
                    continue
                    
                count += dfs((r, c), visited)
            visited.remove(curr)
            return count
        
        num_paths = dfs(start, set())
        return num_paths
