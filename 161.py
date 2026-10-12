# 98. Validate Binary Search Tree

# Time Complexity: O(n), Space Complexity: O(h) where h is height of tree
# The optimal approach is DFS.


class Solution:
    def isValidBST(self, root):
        def validate(node, low, high):
            if not node:
                return True

            if not (low < node.val < high):
                return False

            return (validate(node.left, low, node.val) and
                    validate(node.right, node.val, high))

        return validate(root, float('-inf'), float('inf'))

# The core concept is valid BST requires all nodes in the left subtree to be smaller and all nodes in the right subtree to be greater than the current node. Use DFS with lower and upper bounds to validate each node against its allowed range. Update the bounds recursively: left child gets an upper bound of node.val, and right child gets a lower bound of node.val