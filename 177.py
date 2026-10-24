# 662. Maximum Width of Binary Tree

# The optimal approach is BFS + Position Indexing
# Complexity: Time: O(N), space: O(N) 

from collections import deque

class Solution:
    def widthOfBinaryTree(self, root):
        if root is None:
            return 0

        # Each queue entry contains a node and its virtual index.
        queue = deque([(root, 0)])
        maximum_width = 0

        while queue:
            level_size = len(queue)

            # Normalize indices to avoid unnecessarily large numbers.
            first_index = queue[0][1]
            last_index = 0

            for _ in range(level_size):
                node, index = queue.popleft()

                index -= first_index
                last_index = index

                # Left child occupies position 2*i.
                if node.left:
                    queue.append((node.left, 2 * index))

                # Right child occupies position 2*i + 1.
                if node.right:
                    queue.append((node.right, 2 * index + 1))

            # Include gaps between the first and last nodes.
            maximum_width = max(maximum_width, last_index + 1)

        return maximum_width

# The core concept is BFS (level-order traversal) with positional indices assigned to nodes. Calculate the width at each level using the first and last node positions, accounting for gaps between nodes.