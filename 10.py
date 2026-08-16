# 36. Valid Sudoku

# Time Complexity: O(1) , Space Complexity: O(1)
# For nxn board, the time complexity is O(n^2) and space complexity is O(n). However, since the board size is fixed at 9x9, we can consider it as O(1) for both time and space complexity.

# The optimized approach is to use three sets to keep track of the numbers seen in each row, column, and 3x3 sub-box. 
class Solution(object):
    def isValidSudoku(self, board):
        rows = [set() for _ in range(9)] # Create sets to store numbers seen in each row
        columns = [set() for _ in range(9)] # Create sets to store numbers seen in each column
        boxes = [set() for _ in range(9)] # Create sets to store numbers seen in each 3x3 sub-box

        for r in range(9):
            for c in range(9):
                if board[r][c]==".": # Skip empty cells
                    continue

                num=board[r][c]

                box = 3*(r//3) + (c//3) # Calculate the index of the 3x3 sub-box based on the current row and column

                # Check if the number has already been seen in the current row, column, or sub-box. 
                if num in rows[r]:
                    return False
                if num in columns[c]:
                    return False
                if num in boxes[box]:
                    return False

                # If the number has not been seen, add it to the corresponding row, column, and sub-box sets.
                rows[r].add(num)
                columns[c].add(num)
                boxes[box].add(num)

        return True

# Core concept of this approach is to use three sets to keep track of the numbers seen in each row, column, and 3x3 sub-box. We iterate through the board and for each number, we check if it has already been seen in the corresponding row, column, or sub-box. If it has, we return False. If it hasn't, we add it to the corresponding sets. If we finish iterating through the board without finding any duplicates, we return True. This approach has a time complexity of O(1) since the board size is fixed at 9x9 and a space complexity of O(1) since we are using a constant amount of space for the sets.
                
# Box number is calculated using the formula: box = 3*(r//3) + (c//3). This formula divides the row and column indices by 3 to determine which of the 3x3 sub-boxes the current cell belongs to. The result is a unique index for each of the 9 sub-boxes, allowing us to keep track of the numbers seen in each sub-box separately.       