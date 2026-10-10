# 113. Path Sum II

# Time Complexity: O(nh + S), where n is the number of nodes, h is tree height, and S is the total size of the returned paths
# Space Complexity: O(h), where h is the tree height

# The optimal approach is DFS(Recursion) + Backtracking

class Solution(object):
    def pathSum(self, root, targetSum):
        result = []
        path = []

        def dfs(node, remaining):
            if not node:
                return

            # Add current node to the path
            path.append(node.val)
            remaining -= node.val

            # Check if we reached a leaf with the target sum
            if not node.left and not node.right and remaining == 0:
                result.append(path[:])

            # Explore left and right subtrees
            dfs(node.left, remaining)
            dfs(node.right, remaining)

            # Backtrack: remove current node
            path.pop()

        dfs(root, targetSum)
        return result

# The core concept is to use DFS and backtracking to explore every root-to-leaf path. Add each visited node to path and subtract its value from the remaining target sum. When a leaf is reached with a remaining sum of zero, save a copy of the path in result. After exploring each subtree, remove the current node using path.pop() to backtrack.
