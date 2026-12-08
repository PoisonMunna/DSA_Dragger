# 59 – Spiral Matrix II

# Optimal Approach: Boundary Traversal
# Complexity: Time: O(N²), Space: O(N²)

class Solution(object):
    def generateMatrix(self, n):

        # Create an n x n matrix filled with zeros
        matrix = [[0] * n for _ in range(n)]

        top, bottom = 0, n - 1
        left, right = 0, n - 1

        num = 1

        # Fill the matrix in spiral order
        while top <= bottom and left <= right:

            # Fill left to right
            for i in range(left, right + 1):
                matrix[top][i] = num
                num += 1
            top += 1

            # Fill top to bottom
            for i in range(top, bottom + 1):
                matrix[i][right] = num
                num += 1
            right -= 1

            # Fill right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    matrix[bottom][i] = num
                    num += 1
                bottom -= 1

            # Fill bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    matrix[i][left] = num
                    num += 1
                left += 1

        return matrix

# The core concept is to generate an n × n matrix containing numbers from 1 to n² in spiral order. Initialize an empty matrix filled with zeros and maintain four boundaries: top, bottom, left, and right. Fill the top row, right column, bottom row, and left column sequentially while increasing the number after every insertion. After completing each direction, shrink the corresponding boundary. Continue until all positions are filled and return the matrix.