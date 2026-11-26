# 52. N-Queens II

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(n!), Space: O(n)

class Solution:
    def totalNQueens(self, n):

        # Track occupied columns and diagonals
        cols = set()
        positive_diag = set()  # row + col
        negative_diag = set()  # row - col

        # Recursive function to count valid solutions
        def backtrack(row):

            # Base condition:
            # If all queens are placed, return 1 solution
            if row == n:
                return 1

            # Stores the number of solutions for current row
            count = 0

            # Try placing a queen in every column
            for col in range(n):

                # Check whether the position is under attack
                if (col in cols or
                    (row + col) in positive_diag or
                    (row - col) in negative_diag):
                    continue

                # Choose: Place the queen
                cols.add(col)
                positive_diag.add(row + col)
                negative_diag.add(row - col)

                # Explore: Count solutions from the next row
                count += backtrack(row + 1)

                # Backtrack: Remove the queen
                cols.remove(col)
                positive_diag.remove(row + col)
                negative_diag.remove(row - col)

            # Return total solutions from this row
            return count

        # Start recursion from row 0
        return backtrack(0)


# Core Concept: The core concept is Backtracking (Choose -> Explore -> Undo). We place one queen in each row while checking occupied columns and diagonals using sets. If a position is safe, we place the queen and recursively explore the next row. Each recursive call returns the number of valid solutions found from that row, which is added to count. After exploring, we remove the queen's positions to try another possible arrangement. Finally, backtrack(0) returns the total number of solutions.