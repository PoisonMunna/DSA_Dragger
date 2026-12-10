# Problem 498: Diagonal Traverse

# Optimal Approach: Diagonal Traversal
# Complexity: Time: O(m × n), Space: O(m x n)

class Solution:
    def findDiagonalOrder(self, mat):
        rows, cols = len(mat), len(mat[0])
        result = []

        # Total number of diagonals
        for d in range(rows + cols - 1):
            diagonal = []

            # Starting position of each diagonal
            r = max(0, d - cols + 1)
            c = min(d, cols - 1)

            # Traverse diagonal upward/right or downward/left
            while r < rows and c >= 0:
                diagonal.append(mat[r][c])
                r += 1
                c -= 1

            # Reverse alternate diagonals
            if d % 2 == 0:
                result.extend(diagonal[::-1])
            else:
                result.extend(diagonal)

        return result

# Core Concept: Elements having the same value of row + column belong to the same diagonal. We process diagonals one by one. Since the required traversal alternates between upward and downward directions, we reverse every even-indexed diagonal before adding it to the result.
