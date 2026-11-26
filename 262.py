# 37. Sudoku Solver

# Optimal Approach: Backtracking + Hash Sets
# Complexity: Time: O(9^E), Space: O(E)
# E = Number of empty cells

class Solution:
    def solveSudoku(self, board):

        # Store used numbers in each row
        rows = [set() for _ in range(9)]

        # Store used numbers in each column
        cols = [set() for _ in range(9)]

        # Store used numbers in each 3x3 box
        boxes = [set() for _ in range(9)]

        # Store all empty cell positions
        empty = []

        # Initialize row, column and box sets
        for r in range(9):
            for c in range(9):

                if board[r][c] == ".":
                    empty.append((r, c))

                else:
                    num = board[r][c]
                    box = (r // 3) * 3 + (c // 3)

                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[box].add(num)

        # Recursive function to solve Sudoku
        def backtrack(index):

            # Base condition: All empty cells filled
            if index == len(empty):
                return True

            # Get current empty cell
            r, c = empty[index]

            # Find corresponding 3x3 box
            box = (r // 3) * 3 + (c // 3)

            # Try digits from 1 to 9
            for num in "123456789":

                # Check whether number is already used
                if (num not in rows[r] and
                    num not in cols[c] and
                    num not in boxes[box]):

                    # Choose: Place the number
                    board[r][c] = num

                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[box].add(num)

                    # Explore: Solve next empty cell
                    if backtrack(index + 1):
                        return True

                    # Backtrack: Remove the number
                    board[r][c] = "."

                    rows[r].remove(num)
                    cols[c].remove(num)
                    boxes[box].remove(num)

            # No valid number found
            return False

        # Start solving from first empty cell
        backtrack(0)


# Core Concept: The core concept is Backtracking + Hash Sets. Instead of checking the entire row, column and 3x3 box repeatedly, we maintain sets containing already-used numbers. This makes validity checking approximately O(1). We store empty cells beforehand so recursion only processes empty positions instead of scanning the complete board. If a number is valid, we place it and explore the next cell. If it fails, we remove it from the board and sets to backtrack.