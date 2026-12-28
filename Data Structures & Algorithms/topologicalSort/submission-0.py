class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        graph = {i: [] for i in range(n)}
        indegree = [0] * n
        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1
        
        queue = deque([i for i, n in enumerate(indegree) if n == 0])
        visited = set()
        top_sort = []

        while queue:
            curr = queue.popleft()
            visited.add(curr)
            top_sort.append(curr)

            for next_node in graph[curr]:
                if next_node in visited:
                    continue
                indegree[next_node] -= 1
                if indegree[next_node] == 0:
                    queue.append(next_node)
        
        if len(visited) == n:
            return top_sort
        return []
        