# 700. Search in a Binary Search Tree

# The optimal approach is auxiliary space
# Complexity: Time: O(h), space: O(1) where h is height of tree

class Solution(object):
    def searchBST(self, root, val):
        while root:
            if root.val == val:
                return root
            elif val < root.val:
                root = root.left
            else:
                root = root.right

        return None

# The core concept is use the BST property: left child values are smaller, right child values are larger than the root. Compare val with root.val; if equal, return root. If val < root.val, move left; otherwise, move right.