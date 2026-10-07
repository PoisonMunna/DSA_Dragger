# 199. Binary Tree Right Side View

# Time Complexity: O(n), Space Complexity: O(n) for the queue 
# The optimal approach is Queue + BFS (Breath First Search)

from collections import deque

class Solution:
    def rightSideView(self, root):
        # If tree is empty
        if not root:
            return []

        result = []
        q = deque([root])

        # Process tree level by level
        while q:

            # Number of nodes in the current level
            level_size = len(q)

            for i in range(level_size):
                # Remove the first node from queue
                node = q.popleft()

                # Last node of the level = rightmost node
                if i == level_size - 1:
                    result.append(node.val)

                # Add left child first
                if node.left:
                    q.append(node.left)

                # Add right child
                if node.right:
                    q.append(node.right)

        return result

# The core concept is to use BFS (Breadth-First Search) to traverse the binary tree level by level. At each level, nodes are processed from left to right, so the last node processed is the rightmost node. We store this last node from every level in the result. Thus, BFS + last node of each level = right side view.