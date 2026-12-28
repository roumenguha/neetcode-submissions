/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
private:
    int res_ = INT_MIN;

    int getMax(TreeNode* root) {
        // note: get maximum PATH, not maximum sub-tree
        if (!root) { return 0; }
        int left = getMax(root->left);
        int right = getMax(root->right);
        int path = root->val + max(left, right); // only pick one from left/right
        return max(0, path); // avoid negative sums
    }

    void dfs(TreeNode* root) {
        // considers max of path not including root main-node
        if (!root) { return; }

        int left = getMax(root->left);
        int right = getMax(root->right);
        res_ = max(res_, root->val + left + right);
        dfs(root->left);
        dfs(root->right);
    }
public:
    int maxPathSum(TreeNode* root) {
        dfs(root);
        return res_;
    }
};
