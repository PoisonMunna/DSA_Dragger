# 105. Construct Binary Tree from Preorder and Inorder Traversal

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is HashMap + Recursion + Index Pointer

class Solution(object):
    def buildTree(self, preorder, inorder):
        # Store each value's index in inorder for O(1) average lookup
        pos = {v: i for i, v in enumerate(inorder)}

        # Use a list to track the current preorder index without nonlocal
        pre = [0]

        def build(l, r):
            # If the range is empty, there is no node to create
            if l > r:
                return None

            # The current preorder element is the root
            val = preorder[pre[0]]
            pre[0] += 1  # Move to the next preorder element

            # Create the root node
            root = TreeNode(val)

            # Find the root position in inorder
            mid = pos[val]

            # Build the left subtree using elements before the root
            root.left = build(l, mid - 1)

            # Build the right subtree using elements after the root
            root.right = build(mid + 1, r)

            # Return the constructed subtree
            return root

        # Build the tree using the complete inorder range
        return build(0, len(inorder) - 1)

# The core concept is:

# The first element of preorder is the root.
# Find the root's index in inorder using the hashmap.
# Increment the preorder pointer.
# Elements to the left of the root in inorder belong to the left subtree; elements to the right belong to the right subtree.
# Build the left subtree first, then the right subtree.
# Return the root.

## Build order : Left -> Right