class Solution {
public:
    void islandsAndTreasure(vector<vector<int>>& grid) {
        const int m = grid.size();
        const int n = grid[0].size();

        queue<pair<int, int>> q;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 0) {
                    // Add all gates/treasure chests to queue for multi-source BFS
                    q.push({i, j});
                }
            }
        }

        vector<vector<int>> dirs = {{-1, 0},
                                    {1, 0},
                                    {0, -1},
                                    {0, 1}};
        while (!q.empty()) {
            int row = q.front().first;
            int col = q.front().second;
            q.pop();

            for (int i = 0; i < dirs.size(); i++) {
                int r = row + dirs[i][0];
                int c = col + dirs[i][1];
                
                if (r < 0 || r >= m || c < 0 || c >= n || grid[r][c] != INT_MAX) {
                    // skip out of bounds or cells taht cannot be traversed
                    continue;
                }

                grid[r][c] = grid[row][col] + 1;
                q.push({r, c});
            }
        }
    }
};
