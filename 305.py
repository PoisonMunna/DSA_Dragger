# Problem 73: Set Matrix Zeroes

# Optimal Approach: First Row and First Column as Markers
# Complexity: Time: O(m × n), Space: O(1)

class Solution:
    def setZeroes(self, matrix):
        rows, cols = len(matrix), len(matrix[0])

        # Check whether first row and column contain zero
        first_row = any(matrix[0][j] == 0 for j in range(cols))
        first_col = any(matrix[i][0] == 0 for i in range(rows))

        # Mark rows and columns containing zero
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Set marked positions to zero
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Handle first row and first column
        if first_row:
            matrix[0] = [0] * cols

        if first_col:
            for i in range(rows):
                matrix[i][0] = 0

# Core Concept: Instead of creating separate arrays to track zero rows and columns, use the first row and first column as markers. When a zero is found, mark its corresponding row and column. Then update the matrix using these markers. We separately remember whether the first row and column originally contained zero to avoid losing that information.