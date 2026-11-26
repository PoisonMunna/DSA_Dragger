# 51. N-Queens

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(n!), Space: O(n^2)
# n = Size of the chessboard

class Solution:
    def solveNQueens(self, n):

        # Create an empty chessboard
        board = [["."] * n for _ in range(n)]

        # Stores all valid solutions
        result = []

        # Track occupied columns and diagonals
        cols = set()
        positive_diag = set()  # row + col
        negative_diag = set()  # row - col

        # Recursive function to place queens row by row
        def backtrack(row):

            # Base condition:
            # If all queens are placed, save the board
            if row == n:
                result.append(["".join(r) for r in board])
                return

            # Try placing a queen in every column
            for col in range(n):

                # Check whether the position is under attack
                if (col in cols or
                    (row + col) in positive_diag or
                    (row - col) in negative_diag):
                    continue

                # Choose: Place the queen
                board[row][col] = "Q"

                # Mark column and diagonals as occupied
                cols.add(col)
                positive_diag.add(row + col)
                negative_diag.add(row - col)

                # Explore: Move to the next row
                backtrack(row + 1)

                # Backtrack: Remove the queen
                board[row][col] = "."

                # Remove occupied column and diagonals
                cols.remove(col)
                positive_diag.remove(row + col)
                negative_diag.remove(row - col)

        # Start placing queens from row 0
        backtrack(0)

        # Return all valid board configurations
        return result


# Core Concept: The core concept of this problem is Backtracking (Choose -> Explore -> Undo). We place one queen in each row and check whether its column and both diagonals are safe using sets. If a position is safe, we place the queen and move to the next row recursively. If no valid arrangement is possible, we backtrack by removing the queen and try another column. When all n queens are placed, we store the board as a solution.