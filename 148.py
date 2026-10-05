# 102. Binary Tree Level Order Traversal

# Time Complexity: O(n), Space Complexity: O(n) for the queue 
# The optimal approach is Recursion + DFS (Depth First Search)

from collections import deque  # Import deque for efficient queue operations

class Solution:
    def levelOrder(self, root):

        if not root:             # If tree is empty
            return []            # Return empty list

        result = []              # Stores the final level-order result
        queue = deque([root])    # Add root node to the queue

        while queue:             # Continue until queue becomes empty

            level = []            # Stores nodes of the current level

            # Process all nodes currently present in this level
            for _ in range(len(queue)):

                node = queue.popleft()  # Remove the first node from queue

                level.append(node.val)  # Add node's value to current level

                # Add left child to queue if it exists
                if node.left:
                    queue.append(node.left)

                # Add right child to queue if it exists
                if node.right:
                    queue.append(node.right)

            result.append(level)  # Add completed level to result

        return result              # Return final level-order traversal

# The Core concept is that we need to traverse the binary tree level by level, from top to bottom. The optimal approach is BFS (Breadth-First Search) using a queue. For each level, process all nodes currently in the queue, add their values to the result, and then insert their left and right children. This continues until the queue becomes empty.