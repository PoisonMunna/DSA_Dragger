# 221 – Maximal Square

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def maximalSquare(self, matrix):

        m, n = len(matrix), len(matrix[0])

        # Initialize DP array
        dp = [0] * (n + 1)

        # Store maximum square side length
        max_side = 0

        # Traverse each row
        for i in range(1, m+1):

            # Store previous diagonal value
            prev = 0

            # Traverse each column
            for j in range(1, n+1):

                # Store current top value
                temp = dp[j]

                # Check if current cell contains 1
                if matrix[i-1][j-1] == "1":

                    # Calculate maximum square side
                    dp[j] = 1 + min(
                        dp[j],
                        dp[j-1],
                        prev
                    )

                    # Update maximum side length
                    max_side = max(max_side, dp[j])

                else:
                    dp[j] = 0

                # Update previous diagonal
                prev = temp

        # Return maximum square area
        return max_side * max_side

# Recurrence Relation:
# dp[i][j] = 0 if matrix[i-1][j-1] == "0"
# dp[i][j] = 1 + min(top, left, diagonal) otherwise

# Base Case: dp[0][j] = dp[i][0] = 0

# Core Concept: The core concept is to use Dynamic Programming with space optimization to find the largest square containing only 1s in a binary matrix. The DP array stores the side length of the largest square ending at each cell. If the current cell contains 0, its DP value becomes zero. If it contains 1, calculate one plus the minimum of its top, left, and diagonal values. A variable tracks the maximum square side length found during traversal. Finally, return the square of the maximum side length to obtain the area.