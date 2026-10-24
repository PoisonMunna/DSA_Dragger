# 108. Convert Sorted Array to Binary Search Tree

# The optimal approach is Divide and Conquer
# Complexity: Time: O(N), space: O(log N) 

class Solution:
    def sortedArrayToBST(self, nums):

        def build(left, right):
            # An empty range produces an empty subtree.
            if left > right:
                return None

            # Choose the middle element as the root.
            mid = (left + right) // 2
            node = TreeNode(nums[mid])

            # Build the left subtree from smaller values.
            node.left = build(left, mid - 1)

            # Build the right subtree from larger values.
            node.right = build(mid + 1, right)

            return node

        return build(0, len(nums) - 1)

# The core concept is Divide and Conquer. Choose the middle element as the root, then recursively construct the left and right subtrees from the remaining halves to maintain balance.