# 958. Check Completeness of a Binary Tree

# The optimal approach is BFS (Level-Order Traversal)
# Complexity: Time: O(N), space: O(N)

from collections import deque

class Solution:
    def isCompleteTree(self, root):
        if root is None:
            return True

        queue = deque([root])
        found_null = False

        while queue:
            node = queue.popleft()

            if node is None:
                # All positions after a missing child must be empty.
                found_null = True
                continue

            # A node after a missing position violates completeness.
            if found_null:
                return False

            # Include missing children to preserve level-order positions.
            queue.append(node.left)
            queue.append(node.right)

        return True

# The core concept is BFS and level-order traversal. Once a missing child position is encountered, every subsequent position must be empty; otherwise, the tree is not complete.