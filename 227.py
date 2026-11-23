# 695 – Max Area of Island

# Optimal Approach: Depth-First Search (DFS) – Flood Fill
# Complexity: Time: O(m × n), Space: O(m × n)

class Solution(object):
    def maxAreaOfIsland(self, grid):

        # Get the number of rows and columns
        rows = len(grid)
        cols = len(grid[0])

        # Stores the maximum island area
        maxArea = 0

        # DFS function to calculate the area of an island
        def dfs(r, c):

            # Check if the current position is outside the grid
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return 0

            # Stop if the current cell is water or already visited
            if grid[r][c] == 0:
                return 0

            # Mark the current land cell as visited
            grid[r][c] = 0

            # Start with the current cell's area
            area = 1

            # Explore the four adjacent directions
            area += dfs(r - 1, c)  # Up
            area += dfs(r + 1, c)  # Down
            area += dfs(r, c - 1)  # Left
            area += dfs(r, c + 1)  # Right

            # Return the total area of the island
            return area

        # Traverse every cell in the grid
        for r in range(rows):
            for c in range(cols):

                # Check if the current cell contains land
                if grid[r][c] == 1:

                    # Calculate the area of the current island
                    area = dfs(r, c)

                    # Update the maximum island area
                    maxArea = max(maxArea, area)

        # Return the largest island area
        return maxArea

# The core concept is to find the maximum area of a connected group of land cells (1) in a grid. Traverse every cell, and whenever you find unvisited land, apply DFS to explore all connected land cells in four directions (up, down, left, right). Mark each visited cell as water (0) to avoid counting it again. Start the area at 1 for the current land cell and add the areas returned by all four recursive DFS calls. Finally, compare each island's area with maxArea and return the largest value.