# 145. Binary Tree Postorder Traversal

# Time Complexity: O(n), Space Complexity: O(h) average, O(n) worst case
# The optimal approach is DFS using a stack

class Solution:
    def postorderTraversal(self, root):
        if not root:
            return []

        stack = [root]
        result = []

        while stack:
            node = stack.pop()
            result.append(node.val)

            # Left first, then right
            if node.left:
                stack.append(node.left)

            if node.right:
                stack.append(node.right)

        return result[::-1]

# The core concept is to traverse a binary tree in Postorder: Left → Right → Root. First, recursively visit the left subtree, then the right subtree, and finally add the current node to the result. It can be solved using recursion or an iterative stack-based approach.