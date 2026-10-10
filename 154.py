# 106. Construct Binary Tree from Inorder and Postorder Traversal

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is HashMap + Recursion + Index Pointer

class Solution(object):
    def buildTree(self, inorder, postorder):
        # Store each value's index in inorder for O(1) average lookup
        pos = {v: i for i, v in enumerate(inorder)}

        # Start from the last element of postorder
        # Use a list to track the index without nonlocal
        post = [len(postorder) - 1]

        def build(l, r):
            # If the range is empty, there is no node to create
            if l > r:
                return None

            # The current postorder element is the root
            val = postorder[post[0]]
            post[0] -= 1  # Move backward through postorder

            # Create the root node
            root = TreeNode(val)

            # Find the root position in inorder
            mid = pos[val]

            # Build the right subtree first because we process
            # postorder backward: root -> right -> left
            root.right = build(mid + 1, r)

            # Build the left subtree
            root.left = build(l, mid - 1)

            # Return the constructed subtree
            return root

        # Build the tree using the complete inorder range
        return build(0, len(inorder) - 1)

# The core concept is:

# The last element of postorder is the root.
# Find the root's index in inorder using the hashmap.
# Decrement the postorder pointer.
# Elements to the right of the root in inorder belong to the right subtree; elements to the left belong to the left subtree.
# Build the right subtree first, then the left subtree.
# Return the root.

## Build order : Right -> Left