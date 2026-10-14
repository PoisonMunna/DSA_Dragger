# 701. Insert into a Binary Search Tree

# The optimal approach is auxiliary space
# Complexity: Time: O(h), space: O(1) where h is height of tree

class Solution(object):
    def insertIntoBST(self, root, val):
        # If the tree is empty, create and return a new node
        if root is None:
            return TreeNode(val)

        # Start traversing from the root
        curr = root

        # Keep searching until the correct position is found
        while True:
            # If value is smaller, go to the left subtree
            if val < curr.val:

                # If the left child is empty, insert the new node
                if curr.left is None:
                    curr.left = TreeNode(val)
                    break

                # Otherwise, move to the left child
                curr = curr.left

            # If value is greater than or equal, go right
            else:

                # If the right child is empty, insert the new node
                if curr.right is None:
                    curr.right = TreeNode(val)
                    break

                # Otherwise, move to the right child
                curr = curr.right

        # Return the original root of the updated BST
        return root

# The core concept is to start from the root and compare val with the current node's value. If smaller, move left; otherwise, move right. When the correct child position is None, insert a new TreeNode(val) there.

