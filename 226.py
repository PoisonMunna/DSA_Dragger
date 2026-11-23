# 130 – Surrounded Regions

# Optimal Approach: Depth-First Search (DFS) – Boundary Traversal
# Complexity: Time: O(m × n), Space: O(m × n)

class Solution(object):
    def solve(self, board):

        # Get the number of rows and columns
        rows = len(board)
        cols = len(board[0])

        # DFS function to explore connected 'O' cells
        def dfs(r, c):

            # Check if the current position is outside the board
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            # Stop if the current cell is not 'O'
            if board[r][c] != 'O':
                return

            # Mark the current cell as safe
            board[r][c] = '#'

            # Explore the four adjacent directions
            dfs(r - 1, c)  # Up
            dfs(r + 1, c)  # Down
            dfs(r, c - 1)  # Left
            dfs(r, c + 1)  # Right

        # Traverse the first and last columns
        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)

        # Traverse the first and last rows
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)

        # Traverse every cell in the board
        for r in range(rows):
            for c in range(cols):

                # Convert surrounded 'O' cells into 'X'
                if board[r][c] == 'O':
                    board[r][c] = 'X'

                # Restore safe boundary-connected cells
                elif board[r][c] == '#':
                    board[r][c] = 'O'

# The core concept is to capture all regions of 'O' that are completely surrounded by 'X'. First, traverse the boundary cells and apply DFS to find all connected 'O' cells. Mark these cells as '#' because they cannot be surrounded. Then traverse the entire board and convert all remaining 'O' cells into 'X', since they are surrounded by 'X'. Finally, restore all '#' cells back to 'O'. This ensures that only regions connected to the boundary remain unchanged.