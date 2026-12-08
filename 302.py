# 48 – Rotate Image

# Optimal Approach: Transpose + Reverse Each Row
# Complexity: Time: O(N²), Space: O(1)

class Solution(object):
    def rotate(self, matrix):

        n = len(matrix)

        # Transpose the matrix
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Reverse each row
        for row in matrix:
            row.reverse()

# The core concept is to rotate the matrix 90 degrees clockwise using two operations. First, transpose the matrix by swapping elements across its main diagonal, converting rows into columns. Then reverse each row to achieve the clockwise rotation. This approach modifies the original matrix directly without using an additional matrix, making the solution space-efficient.