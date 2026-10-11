# 543. Diameter of Binary Tree

# Time Complexity: O(n), Space Complexity: O(h), h is height of tree
# The optimal approach is postorder DFS


class Solution:
    def diameterOfBinaryTree(self, root):
        self.diameter = 0  # Stores the maximum diameter found

        def dfs(node):
            if not node:
                return 0  # Empty node has height 0

            # Calculate the height of left and right subtrees
            left = dfs(node.left)
            right = dfs(node.right)

            # Diameter through this node = left height + right height
            self.diameter = max(self.diameter, left + right)

            # Return height of current node to its parent
            return 1 + max(left, right)

        dfs(root)  # Start DFS traversal
        return self.diameter  # Return the maximum diameter

# The core concept is that for each node, calculate the heights of its left and right subtrees using DFS. The diameter passing through that node is left_height + right_height, measured in edges. Update the global maximum and return the node's height to its parent.