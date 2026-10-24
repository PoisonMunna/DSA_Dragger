# 114. Flatten Binary Tree to Linked List

# The optimal approach is Reverse preorder traversal
# Complexity: Time: O(N), space: O(H) where H is recursion stack space.

class Solution:
    def flatten(self, root):
        # Stores the previously processed node.
        self.prev = None

        def dfs(node):
            if node is None:
                return

            # Reverse preorder: Right -> Left -> Root.
            dfs(node.right)
            dfs(node.left)

            # Connect the current node to the processed list.
            node.right = self.prev

            # The flattened tree must have no left children.
            node.left = None

            # Current node becomes the previous node.
            self.prev = node

        dfs(root)

# The core concept is modifying a binary tree in place to form a linked list following preorder traversal. Rearrange the left and right pointers so that every node's left pointer is null and the right pointer points to the next node.