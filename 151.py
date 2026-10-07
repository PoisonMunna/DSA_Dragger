# 94. Binary Tree Inorder Traversal

# Time Complexity: O(n), Space Complexity: O(h) average, O(n) worst case
# The optimal approach is DFS using a stack

class Solution:
    def inorderTraversal(self, root):
        result = []
        stack = []
        curr = root

        while curr or stack:
            # Go as far left as possible
            while curr:
                stack.append(curr)
                curr = curr.left

            # Process node
            curr = stack.pop()
            result.append(curr.val)

            # Move to right subtree
            curr = curr.right

        return result

# The core concept is Inorder Traversal visits nodes in the order Left → Root → Right. We can use a stack to simulate recursion and keep going left until there is no left child. Then we pop the node, add its value, and move to its right subtree.