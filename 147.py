# 101. Symmetric Tree

# Time Complexity: O(n), Space Complexity: O(h) ,where h is tree height
# The optimal approach is Recursion + DFS (Depth First Search)

class Solution:
    def isSymmetric(self, root):
        def mirror(left, right):

            # If both nodes are empty, they are the same
            if not left and not right:
                return True

            # If only one node is empty, trees are different
            if not left or not right:
                return False

            # If values are different
            if left.val != right.val:
                return False

            return mirror(left.left, right.right) and mirror(left.right, right.left)

        return mirror(root.left, root.right)

# The Core concept is that binary tree is symmetric if its left and right subtrees are mirror images of each other. We recursively compare two nodes: their values must be equal, and the left child of one must match the right child of the other, while the right child matches the left. If all corresponding nodes satisfy this condition, the tree is symmetric.