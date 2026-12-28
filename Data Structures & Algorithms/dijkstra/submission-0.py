class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        graph = {i: [] for i in range(n)}
        for start, end, weight in edges:
            graph[start].append((weight, end))

        distances = [float('inf')] * n
        distances[src] = 0

        heap = [(0, src)]
        while heap:
            curr_dist, curr_node = heapq.heappop(heap)
            if curr_dist > distances[curr_node]: continue

            for weight, neighbor in sorted(graph[curr_node]):
                dist = curr_dist + weight
                if dist < distances[neighbor]:
                    distances[neighbor] = dist
                    heapq.heappush(heap, (dist, neighbor))
        
        output = {k: v if v != float('inf') else -1 for k, v in enumerate(distances)}
        return output