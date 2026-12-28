class Solution {
public:
    const int EMPTY{0};
    const int FRESH{1};
    const int ROTTEN{2};
    const vector<pair<int, int>> dirs = {{1, 0},
                                         {0, 1},
                                         {-1, 0},
                                         {0, -1}};

    int orangesRotting(vector<vector<int>>& grid) {
        int m = grid.size();
        int n = grid[0].size();

        int freshes = 0;
        queue<pair<int, int>> rottens;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == ROTTEN) {
                    rottens.emplace(i, j);
                }
                else if (grid[i][j] == FRESH) {
                    freshes++;
                }
            }
        }

        if (rottens.empty()) { return freshes == 0 ? 0 : -1; }

        int minutes = -1;
        while (!rottens.empty()) {
            int level_size = rottens.size();
            minutes++;

            for (int i = 0; i < level_size; i++) {
                const auto [x, y] = rottens.front();
                rottens.pop();

                for (const auto& [dx, dy] : dirs) {
                    int r = x + dx;
                    int c = y + dy;

                    if (r < 0 || r >= m || c < 0 || c >= n) { continue; }

                    if (grid[r][c] == FRESH) {
                        grid[r][c] = ROTTEN;
                        freshes--;
                        rottens.emplace(r, c);
                    }
                }
            }
        }

        return freshes == 0 ? minutes : -1;
    };
};
