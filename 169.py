# 450. Delete Node in a BST

# The optimal approach is auxiliary space (BST)
# Complexity: Time: O(h), space: O(1) where h is height of tree

class Solution(object):
    def deleteNode(self, root, key):
        if root is None:
            return None

        if key < root.val:
            root.left = self.deleteNode(root.left, key)

        elif key > root.val:
            root.right = self.deleteNode(root.right, key)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            curr = root.right
            while curr.left:
                curr = curr.left

            root.val = curr.val
            root.right = self.deleteNode(root.right, curr.val)

        return root

# The core concept is search for the node using the BST property: smaller values go left, larger values go right. If the node has 0 or 1 child, replace it with its existing child (or None). If it has 2 children, replace its value with the inorder successor (smallest value in the right subtree), then delete the successor.