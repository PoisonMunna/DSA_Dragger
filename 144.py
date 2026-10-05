# 104. Maximum Depth of Binary Tree

# Time Complexity: O(n), Space Complexity: O(h) ,where h is tree height
# The optimal approach is Recursion + DFS (Depth First Search)

class Solution(object):

    def maxDepth(self, root):

        # If the tree is empty, depth is 0
        if root is None:
            return 0

        # Find the maximum depth of the left subtree
        left = self.maxDepth(root.left)

        # Find the maximum depth of the right subtree
        right = self.maxDepth(root.right)

        # Add 1 for the current node and take the deeper subtree
        return 1 + max(left, right)

# The core concept is recursion with DFS (Depth First Search). For each node, recursively find the depth of its left and right subtrees and take the larger one. Then add 1 for the current node. If the node is None, return 0.