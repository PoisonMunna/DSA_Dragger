# 572. Subtree of Another Tree

# Time Complexity: O(m x n), Space Complexity: O(h), h is height of tree
# The optimal approach is DFS


class Solution:
    def isSubtree(self, root, subRoot):
        if not subRoot:
            return True

        if not root:
            return False

        # Check whether both trees are identical
        if self.isSameTree(root, subRoot):
            return True

        # Search in left and right subtrees
        return (self.isSubtree(root.left, subRoot) or
                self.isSubtree(root.right, subRoot))

    def isSameTree(self, p, q):
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))

# The core concept is to use DFS to traverse every node of the main tree and check whether the subtree rooted at that node matches subRoot. The helper function isSameTree() compares node values and structure recursively. If any subtree matches exactly, return True; otherwise, return False.
