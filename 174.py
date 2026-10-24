# 236. Lowest Common Ancestor of a Binary Tree

# The optimal approach is Recursive DFS
# Complexity: Time: O(N), space: O(H) where H is recursion stack space.

class Solution:
    def lowestCommonAncestor(self, root, p, q):

        # Stop if the current node is empty or matches a target.
        if root is None or root == p or root == q:
            return root

        # Search for p or q in the left subtree.
        left = self.lowestCommonAncestor(root.left, p, q)

        # Search for p or q in the right subtree.
        right = self.lowestCommonAncestor(root.right, p, q)

        # Targets found on opposite sides:
        # the current node is their lowest common ancestor.
        if left and right:
            return root

        # Otherwise, propagate whichever target was found.
        return left if left else right

# The core concept is DFS and recursion. Find the lowest node in the tree that has both target nodes as descendants, allowing a node to be its own descendant.