# 1091 – Shortest Path in Binary Matrix

# Optimal Approach: Breadth First Search (BFS) + Queue + Visited Set
# Complexity: Time: O(N × N), Space: O(N × N)

from collections import deque

class Solution(object):
    def shortestPathBinaryMatrix(self, grid):

        # Get the number of rows and columns
        n = len(grid)

        # Check whether the starting or ending cell is blocked
        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        # Initialize the BFS queue with the starting cell and path length
        queue = deque([(0, 0, 1)])

        # Mark the starting cell as visited
        visited = set()
        visited.add((0, 0))

        # Define all eight possible movement directions
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        # Traverse the grid using BFS
        while queue:

            # Remove the first cell and its current path length
            r, c, length = queue.popleft()

            # Check whether the destination cell is reached
            if r == n - 1 and c == n - 1:
                return length

            # Explore all eight neighboring directions
            for dr, dc in directions:

                # Calculate the neighboring cell coordinates
                nr = r + dr
                nc = c + dc

                # Check whether the neighboring cell is inside the grid
                if 0 <= nr < n and 0 <= nc < n:

                    # Check whether the cell is open and not visited
                    if grid[nr][nc] == 0 and (nr, nc) not in visited:

                        # Mark the neighboring cell as visited
                        visited.add((nr, nc))

                        # Add the neighboring cell with increased path length
                        queue.append((nr, nc, length + 1))

        # Return -1 if no valid path exists
        return -1

# The core concept is to find the shortest clear path from the top-left cell to the bottom-right cell. First, check whether the starting and ending cells are blocked. Then use BFS to explore all eight possible neighboring directions. Maintain a queue containing the row, column, and current path length. Mark each visited cell to avoid processing it again. Since BFS explores cells level by level, the first time the destination is reached, its path length is the shortest. If no valid path exists, return -1.