# 112. Path Sum

# Time Complexity: O(n), Space Complexity: O(h), where h is the tree height
# The optimal approach is DFS(Recursion)

class Solution(object):
    def hasPathSum(self, root, targetSum):
        # Empty tree has no valid path
        if not root:
            return False

        # Check whether the current node is a leaf
        if not root.left and not root.right:
            return root.val == targetSum

        # Subtract current node value and search both subtrees
        remaining = targetSum - root.val

        return (
            self.hasPathSum(root.left, remaining) or
            self.hasPathSum(root.right, remaining)
        )

# The core concept is to use DFS (recursion) to traverse the binary tree from root to leaf. Subtract each node's value from targetSum as you move down the tree. When you reach a leaf node (no left or right child), check whether its value equals the remaining target sum. Return True if either subtree has a valid path; otherwise, return False.
