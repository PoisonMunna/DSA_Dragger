# 542 – 01 Matrix

# Optimal Approach: Breadth-First Search (BFS) – Multi-Source BFS
# Complexity: Time: O(m × n), Space: O(m × n)

from collections import deque

class Solution(object):
    def updateMatrix(self, mat):

        # Get the number of rows and columns
        rows = len(mat)
        cols = len(mat[0])

        # Initialize the queue for BFS
        queue = deque()

        # Initialize the distance matrix with -1
        dist = [[-1] * cols for _ in range(rows)]

        # Traverse every cell in the matrix
        for r in range(rows):
            for c in range(cols):

                # If the current cell is 0
                if mat[r][c] == 0:

                    # Distance from zero to itself is 0
                    dist[r][c] = 0

                    # Add all zero cells to the queue
                    queue.append((r, c))

        # Define four possible movement directions
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        # Process all cells using BFS
        while queue:

            # Remove the front cell from the queue
            r, c = queue.popleft()

            # Explore all four adjacent directions
            for dr, dc in directions:

                # Calculate the neighboring cell position
                nr = r + dr
                nc = c + dc

                # Check if the neighboring position is valid
                if 0 <= nr < rows and 0 <= nc < cols:

                    # Check if the neighbor has not been visited
                    if dist[nr][nc] == -1:

                        # Update its distance from the nearest zero
                        dist[nr][nc] = dist[r][c] + 1

                        # Add the neighbor to the queue
                        queue.append((nr, nc))

        # Return the distance matrix
        return dist

# The core concept is to calculate the distance of every cell containing 1 from its nearest cell containing 0. First, traverse the entire matrix and add all zero cells to the BFS queue with distance 0. This is called Multi-Source BFS because the search starts from multiple sources simultaneously. Then process the queue and explore all four adjacent directions (up, down, left, right). If a neighboring cell has not been visited, update its distance by adding 1 to the current cell's distance and add it to the queue. Since BFS explores cells level by level, the first time a cell is visited gives its shortest distance to the nearest zero. Finally, return the distance matrix.