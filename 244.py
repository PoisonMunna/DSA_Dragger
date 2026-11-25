# 934 – Shortest Bridge

# Optimal Approach: Depth First Search (DFS) + Breadth First Search (BFS)
# Complexity: Time: O(N × N), Space: O(N × N)

from collections import deque

class Solution(object):
    def shortestBridge(self, grid):

        # Get the number of rows and columns
        n = len(grid)

        # Initialize the BFS queue
        queue = deque()

        # Initialize the visited set
        visited = set()

        # DFS function to find and mark the first island
        def dfs(r, c):

            # Check whether the cell is outside the grid
            if r < 0 or r >= n or c < 0 or c >= n:
                return

            # Check whether the cell is water or already visited
            if grid[r][c] == 0 or (r, c) in visited:
                return

            # Mark the current land cell as visited
            visited.add((r, c))

            # Add the current island cell to the BFS queue
            queue.append((r, c))

            # Explore the upper neighboring cell
            dfs(r - 1, c)

            # Explore the lower neighboring cell
            dfs(r + 1, c)

            # Explore the left neighboring cell
            dfs(r, c - 1)

            # Explore the right neighboring cell
            dfs(r, c + 1)

        # Find the first island in the grid
        found = False

        # Traverse all rows
        for r in range(n):

            # Traverse all columns
            for c in range(n):

                # Check whether the current cell belongs to an island
                if grid[r][c] == 1:

                    # Mark the entire first island using DFS
                    dfs(r, c)

                    # Stop searching after finding the first island
                    found = True
                    break

            # Stop the outer loop after finding the first island
            if found:
                break

        # Initialize the number of water cells to flip
        steps = 0

        # Perform BFS to reach the second island
        while queue:

            # Process all cells at the current BFS level
            for _ in range(len(queue)):

                # Remove the first cell from the queue
                r, c = queue.popleft()

                # Explore all four neighboring directions
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:

                    # Calculate the neighboring cell coordinates
                    nr = r + dr
                    nc = c + dc

                    # Check whether the neighboring cell is inside the grid
                    if 0 <= nr < n and 0 <= nc < n:

                        # Check whether the neighboring cell belongs to the second island
                        if grid[nr][nc] == 1 and (nr, nc) not in visited:
                            return steps

                        # Check whether the neighboring cell is unvisited water
                        if grid[nr][nc] == 0 and (nr, nc) not in visited:

                            # Mark the water cell as visited
                            visited.add((nr, nc))

                            # Add the water cell to the BFS queue
                            queue.append((nr, nc))

            # Increase the number of water layers explored
            steps += 1

        # Return the minimum number of water cells to flip
        return steps

# The core concept is to find the shortest bridge between two islands by combining DFS and BFS. First, use DFS to identify and mark all cells belonging to the first island. Add these cells to a BFS queue. Then use multi-source BFS to explore the surrounding water cells level by level. Each BFS level represents one additional water layer. When BFS reaches the second island, return the current number of steps because it represents the minimum number of water cells that must be flipped to connect both islands.