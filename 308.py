# Problem 885: Spiral Matrix III

# Optimal Approach: Spiral Traversal
# Complexity: Time: O(max(rows, cols)²), Space: O(rows × cols)

class Solution:
    def spiralMatrixIII(self, rows, cols,
                        rStart, cStart):

        result = [[rStart, cStart]]

        # Right, Down, Left, Up
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        r, c = rStart, cStart
        steps = 1
        d = 0

        # Continue until all cells are visited
        while len(result) < rows * cols:

            # Two directions use the same step length
            for _ in range(2):
                dr, dc = directions[d]

                for _ in range(steps):
                    r += dr
                    c += dc

                    # Include only cells inside the matrix
                    if 0 <= r < rows and 0 <= c < cols:
                        result.append([r, c])

                d = (d + 1) % 4

            # Increase spiral movement length
            steps += 1

        return result

# Core Concept: Spiral traversal follows four directions: right, down, left and up. The movement length increases after every two directions. For example, the movement pattern is 1, 1, 2, 2, 3, 3.... We keep moving even outside the matrix because the spiral must continue naturally, but only valid coordinates are added to the result.