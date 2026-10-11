# 124. Binary Tree Maximum Path Sum

# Time Complexity: O(n), Space Complexity: O(h), h is height of tree
# The optimal approach is postorder DFS

class Solution:
    def maxPathSum(self, root):
        self.ans = float('-inf')

        def dfs(node):
            if not node:
                return 0

            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Path passing through this node
            self.ans = max(
                self.ans,
                node.val + left + right
            )

            # Return the best one-sided path
            return node.val + max(left, right)

        dfs(root)
        return self.ans

# The core concept is to use DFS (postorder traversal) to calculate the maximum path sum for each node. Ignore negative contributions using max(0, sum), since they decrease the total. Update the global maximum with node.val + left + right, allowing the path to pass through both children. Return node.val + max(left, right) to the parent because a path can extend in only one direction.