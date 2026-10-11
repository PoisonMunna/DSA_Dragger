# 235. Lowest Common Ancestor of a Binary Search Tree

# Time Complexity: O(h), Space Complexity: O(1)
# The optimal approach is DFS

class Solution:
    def lowestCommonAncestor(self, root, p, q):
        while root:
            # Both nodes are in the left subtree
            if p.val < root.val and q.val < root.val:
                root = root.left

            # Both nodes are in the right subtree
            elif p.val > root.val and q.val > root.val:
                root = root.right

            # Nodes split here, or root equals p or q
            else:
                return root

# The core concept is use the BST property to find the lowest common ancestor efficiently. If both nodes are smaller than the current node, move left; if both are larger, move right. Otherwise, the current node is the LCA because the nodes split across its subtrees or one node is the current node.
