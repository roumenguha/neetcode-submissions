class Solution:
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        
        graph = {i: [] for i in range(n)}
        for start, end, weight in edges:
            graph[start].append((weight, end))
            graph[end].append((weight, start))

        minHeap = [[0, 0]] # [weight, vertex] start bfs at v=0
        mst_cost = 0 # Total weight of the MST
        visited = set()

        while minHeap and len(visited) < n:
            weight, v = heapq.heappop(minHeap)
            if v in visited:
                continue
            visited.add(v)

            mst_cost += weight
            for weight, neighbor in sorted(graph[v]):
                if neighbor not in visited:
                    heapq.heappush(minHeap, [weight, neighbor])

        # Return -1 if not all nodes are visited (unconnected graph)
        return mst_cost if len(visited) == n else -1 