# 417 – Pacific Atlantic Water Flow

# Optimal Approach: Depth-First Search (DFS) – Graph Traversal
# Complexity: Time: O(m × n), Space: O(m × n)

class Solution(object):
    def pacificAtlantic(self, heights):

        # Get the number of rows and columns
        rows = len(heights)
        cols = len(heights[0])

        # Sets store cells that can reach each ocean
        pacific = set()
        atlantic = set()

        # DFS function to explore reachable cells
        def dfs(r, c, visited, prevHeight):

            # Check if the current position is outside the grid
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            # Stop if the cell is already visited
            if (r, c) in visited:
                return

            # Water cannot flow from a lower cell to a higher cell
            if heights[r][c] < prevHeight:
                return

            # Mark the current cell as visited
            visited.add((r, c))

            # Explore the four adjacent directions
            dfs(r - 1, c, visited, heights[r][c])  # Up
            dfs(r + 1, c, visited, heights[r][c])  # Down
            dfs(r, c - 1, visited, heights[r][c])  # Left
            dfs(r, c + 1, visited, heights[r][c])  # Right

        # Start DFS from all cells on the Pacific Ocean borders
        for c in range(cols):
            dfs(0, c, pacific, heights[0][c])

        for r in range(rows):
            dfs(r, 0, pacific, heights[r][0])

        # Start DFS from all cells on the Atlantic Ocean borders
        for c in range(cols):
            dfs(rows - 1, c, atlantic, heights[rows - 1][c])

        for r in range(rows):
            dfs(r, cols - 1, atlantic, heights[r][cols - 1])

        # Stores cells that can reach both oceans
        result = []

        # Find common cells in both visited sets
        for r in range(rows):
            for c in range(cols):

                # Check if the cell can reach both oceans
                if (r, c) in pacific and (r, c) in atlantic:

                    # Add the cell coordinates to the result
                    result.append([r, c])

        # Return all cells that can reach both oceans
        return result

# The core concept is to find cells from which water can flow into both the Pacific and Atlantic Oceans. Instead of checking every cell individually, start DFS from the ocean borders and move in reverse direction. Water normally flows from higher or equal height to lower or equal height, so reverse traversal allows moving from a cell to a neighboring cell with greater or equal height. Maintain two visited sets: one for the Pacific Ocean and one for the Atlantic Ocean. Finally, find the common cells present in both sets. These cells can reach both oceans.