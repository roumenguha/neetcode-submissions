class Solution:
    # Kruskal's algorithm
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        mst_cost = 0
        edges_used = 0
        visited = [False] * n
        min_dist = [float('inf')] * n
        min_dist[0] = 0

        graph = {i: [] for i in range(n)}
        for start, end, weight in edges:
            graph[start].append((weight, end))
            graph[end].append((weight, start))

        while edges_used < n:
            # to connect N vertices into a MST, we must use N-1 edges
            curr_min_edge = float('inf')
            curr_node = -1

            for node in range(n):
                # find lowest-cost node within MST to expand
                if not visited[node] and curr_min_edge > min_dist[node]:
                    curr_min_edge = min_dist[node]
                    curr_node = node

            if curr_node == -1:
                break

            mst_cost += curr_min_edge
            edges_used += 1
            visited[curr_node] = True
            print(f"curr_node: {curr_node}, edges_used: {edges_used}, visited: {visited}")

            for weight, next_node in sorted(graph[curr_node]):
                # for this neighbor, update all distances to next nodes
                if not visited[next_node] and min_dist[next_node] > weight:
                    min_dist[next_node] = weight

        return mst_cost if edges_used == n else -1