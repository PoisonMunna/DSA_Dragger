# 329 – Longest Increasing Path in a Matrix

# Optimal Approach: Topological Sorting (Kahn's Algorithm) + BFS
# Complexity: Time: O(M × N), Space: O(M × N)

from collections import deque

class Solution(object):
    def longestIncreasingPath(self, matrix):

        # Get the number of rows and columns
        m = len(matrix)
        n = len(matrix[0])

        # Define all four movement directions
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Initialize the indegree matrix
        indegree = [[0] * n for _ in range(m)]

        # Traverse all cells in the matrix
        for r in range(m):

            # Traverse all columns
            for c in range(n):

                # Check all four neighboring directions
                for dr, dc in directions:

                    # Calculate the neighboring cell coordinates
                    nr = r + dr
                    nc = c + dc

                    # Check whether the neighboring cell is inside the matrix
                    if 0 <= nr < m and 0 <= nc < n:

                        # Check whether the neighboring value is greater
                        if matrix[nr][nc] > matrix[r][c]:

                            # Increase the indegree of the greater neighboring cell
                            indegree[nr][nc] += 1

        # Initialize the BFS queue
        queue = deque()

        # Add all cells having zero indegree
        for r in range(m):

            # Traverse all columns
            for c in range(n):

                # Check whether the current cell has zero indegree
                if indegree[r][c] == 0:

                    # Add the cell to the BFS queue
                    queue.append((r, c))

        # Initialize the longest increasing path length
        pathLength = 0

        # Perform BFS using topological sorting
        while queue:

            # Process all cells at the current BFS level
            for _ in range(len(queue)):

                # Remove the first cell from the queue
                r, c = queue.popleft()

                # Explore all four neighboring directions
                for dr, dc in directions:

                    # Calculate the neighboring cell coordinates
                    nr = r + dr
                    nc = c + dc

                    # Check whether the neighboring cell is inside the matrix
                    if 0 <= nr < m and 0 <= nc < n:

                        # Check whether the neighboring value is greater
                        if matrix[nr][nc] > matrix[r][c]:

                            # Decrease the indegree of the greater neighboring cell
                            indegree[nr][nc] -= 1

                            # Check whether the indegree becomes zero
                            if indegree[nr][nc] == 0:

                                # Add the neighboring cell to the BFS queue
                                queue.append((nr, nc))

            # Increase the path length after processing one BFS level
            pathLength += 1

        # Return the longest increasing path length
        return pathLength

# The core concept is to find the longest increasing path in a matrix using topological sorting. First, calculate the indegree of every cell by counting its smaller neighboring cells. Add all cells having zero indegree to the BFS queue because they have no smaller neighbors. Then process the queue level by level. For every cell, visit its greater neighbors, decrease their indegree, and add them to the queue when their indegree becomes zero. Each BFS level represents one step in an increasing path. The total number of BFS levels gives the length of the longest increasing path.