class Solution {

    const vector<pair<int, int>> dirs = {{1, 0},
                                        {0, 1},
                                        {-1, 0},
                                        {0, -1}};

public:
    vector<vector<int>> pacificAtlantic(vector<vector<int>>& heights) {
        int ROWS = heights.size();
        int COLS = heights[0].size();

        // We can use the Depth First Search (DFS) algorithm starting from the
        // border cells of the grid. However, we reverse the condition such that
        // the next visiting cell should have a height greater than or equal to
        // the current cell. For the top and left borders connected to the Pacific
        // Ocean, we use a hash set called pacific and run a DFS from each of these
        // cells, visiting nodes recursively. Similarly, for the bottom and right
        // borders connected to the Atlantic Ocean, we use a hash set called atlantic
        // and run a DFS. The required coordinates are the cells that exist in both
        // the pacific and atlantic sets.

        // We perform DFS from the border cells, using their respective hash sets. 
        // During the DFS, we recursively visit the neighbouring cells that are unvisited
        // and have height greater than or equal to the current cell's height and add the
        // current cell's coordinates to the corresponding hash set. Once the DFS completes,
        // we traverse the grid and check if a cell exists in both the hash sets. If so, we
        // add that cell to the result list.

        vector<vector<bool>> pacific(ROWS, vector<bool>(COLS, false));
        vector<vector<bool>> atlantic(ROWS, vector<bool>(COLS, false));

        for (int c = 0; c < COLS; c++) {
            dfs(0, c, pacific, heights);
            dfs(ROWS - 1, c, atlantic, heights);
        }
        for (int r = 0; r < ROWS; r++) {
            dfs(r, 0, pacific, heights);
            dfs(r, COLS - 1, atlantic, heights);
        }

        vector<vector<int>> res;
        for (int r = 0; r < ROWS; r++) {
            for (int c = 0; c < COLS; c++) {
                if (pacific[r][c] && atlantic[r][c]) {
                    res.push_back({r, c});
                }
            }
        }
        return res;
    };

private:
    void dfs(int r, int c, vector<vector<bool>>& ocean, vector<vector<int>>& heights) {
        ocean[r][c] = true;
        for (const auto& [dr, dc] : dirs) {
            int nr = r + dr, nc = c + dc;

            if (nr < 0 || nr >= heights.size() || nc < 0 || nc >= heights[0].size()) { continue; }

            if (ocean[nr][nc] || heights[nr][nc] < heights[r][c]) { continue; }

            dfs(nr, nc, ocean, heights);
        }
    };

};
