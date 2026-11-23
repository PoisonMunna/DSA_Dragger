# 200 – Number of Islands

# Optimal Approach: Depth-First Search (DFS) – Flood Fill
# Complexity: Time: O(m × n), Space: O(m × n)

class Solution(object):
    def numIslands(self, grid):

        # Get the number of rows and columns
        rows = len(grid)
        cols = len(grid[0])

        # Stores the total number of islands
        count = 0

        # DFS function to explore connected land cells
        def dfs(r, c):

            # Check if the current position is outside the grid
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            # Stop if the current cell is water or already visited
            if grid[r][c] == '0':
                return

            # Mark the current land cell as visited
            grid[r][c] = '0'

            # Explore the four adjacent directions
            dfs(r - 1, c)  # Up
            dfs(r + 1, c)  # Down
            dfs(r, c - 1)  # Left
            dfs(r, c + 1)  # Right

        # Traverse every cell in the grid
        for r in range(rows):
            for c in range(cols):

                # Check if the current cell contains land
                if grid[r][c] == '1':

                    # Found a new island
                    count += 1

                    # Explore the entire connected island
                    dfs(r, c)

        # Return the total number of islands
        return count

# The core concept is to count connected groups of land ('1') in a grid. Traverse every cell, and whenever you find unvisited land, increment the island count and apply DFS to explore all connected land cells in four directions (up, down, left, right). Mark each visited cell as water ('0') so it is not counted again. Repeat this process until the entire grid is traversed.