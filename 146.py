# 226. Invert Binary Tree

# Time Complexity: O(n), Space Complexity: O(h) ,where h is tree height
# The optimal approach is Recursion + DFS (Depth First Search)

class Solution:
    def invertTree(self, root):
        if root is None:
            return None

        root.left, root.right = root.right, root.left # swaping

        self.invertTree(root.left)
        self.invertTree(root.right)

        return root

# The core concept is to recursively swap the left and right child of every node in the binary tree. We use DFS (Depth-First Search) to visit each node and perform the swap. The process continues until we reach None nodes. 

