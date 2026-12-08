# 54 – Spiral Matrix

# Optimal Approach: Boundary Traversal
# Complexity: Time: O(M × N), Space: O(1) auxiliary

class Solution(object):
    def spiralOrder(self, matrix):

        result = []

        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        # Traverse until all boundaries are crossed
        while top <= bottom and left <= right:

            # Traverse left to right
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Traverse top to bottom
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            # Traverse right to left
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    result.append(matrix[bottom][i])
                bottom -= 1

            # Traverse bottom to top
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result

# The core concept is to traverse the matrix in spiral order using four boundaries: top, bottom, left, and right. First, traverse the top row from left to right and move the top boundary downward. Next, traverse the right column from top to bottom and move the right boundary leftward. Then traverse the bottom row from right to left and move the bottom boundary upward. Finally, traverse the left column from bottom to top and move the left boundary rightward. Repeat this process until all elements are visited. Boundary conditions prevent duplicate traversal.