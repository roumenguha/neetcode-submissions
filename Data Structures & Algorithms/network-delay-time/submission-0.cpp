class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
        // create and populate adjacency list
        vector<vector<pair<int, int>>> adj(n + 1);
        for (const auto& edge : times) {
            adj[edge[0]].emplace_back(edge[1], edge[2]);
        }

        // set up priority queue
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
        pq.push({0, k}); // add start node k with cost 0

        vector<int> dist(n + 1, INT_MAX);
        dist[k] = 0; // initialize dist for start node k

        while (!pq.empty()) {
            auto [curr_dist, node] = pq.top();
            pq.pop();

            if (curr_dist > dist[node]) { continue; }

            for (const auto& [adj_node, weight] : adj[node]) {
                if (curr_dist + weight < dist[adj_node]) {
                    dist[adj_node] = curr_dist + weight;
                    pq.push({dist[adj_node], adj_node});
                }
            }
        }

        int max_dist = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == INT_MAX) return -1; // unreachable node
            max_dist = max(max_dist, dist[i]);
        }
        return max_dist;
    }
};