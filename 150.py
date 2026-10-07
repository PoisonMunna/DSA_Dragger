# 144. Binary Tree Preorder Traversal

# Time Complexity: O(n), Space Complexity: O(h) average, O(n) worst case
# The optimal approach is DFS using a stack

class Solution:
    def preorderTraversal(self, root):
        if not root:
            return []

        result = []
        stack = [root]

        while stack:
            node = stack.pop()
            result.append(node.val)

            # Right first because stack is LIFO
            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return result

# The core concept is Preorder Traversal, where we visit nodes in the order Root → Left → Right. We use a stack (LIFO) to simulate DFS; for each node, we process it first, then push its right child before its left child so the left child is popped first.