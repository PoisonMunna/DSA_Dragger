# 100. Same Tree

# Time Complexity: O(n), Space Complexity: O(h) ,where h is tree height
# The optimal approach is Recursion + DFS (Depth First Search)

class Solution:
    def isSameTree(self, p, q):

        # If both nodes are empty, they are the same
        if p is None and q is None:
            return True

        # If only one node is empty, trees are different
        if p is None or q is None:
            return False

        # If values are different, trees are different
        if p.val != q.val:
            return False

        # Recursively compare left and right subtrees
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))

# The core concept uses recursion + DFS to compare two binary trees. At each node, check whether both nodes have the same value, then recursively compare their left and right subtrees. If both are None, they are equal; if only one is None or their values differ, the trees are not the same.