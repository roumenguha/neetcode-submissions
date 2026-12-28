class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        start = (0, 0)
        target = (m - 1, n - 1)

        queue = deque()
        visited = set()

        queue.append(start)
        visited.add(start)
        level_dist = 0
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        while queue:
            current_level_size = len(queue)
            
            for _ in range(current_level_size):
                curr = queue.popleft()
                if curr == target: return level_dist

                for dr, dc in directions:
                    r, c = curr[0] + dr, curr[1] + dc

                    if not (0 <= r < m and 0 <= c < n):
                        continue
                    if grid[r][c] == 1:
                        continue
                    if (r, c) in visited:
                        continue
                    queue.append((r, c))
                    visited.add((r, c))
            level_dist += 1

        return -1