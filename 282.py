# 64 – Minimum Path Sum

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def minPathSum(self, grid):

        m, n = len(grid), len(grid[0])

        # Initialize DP array
        dp = [0] * n

        # Initialize starting position
        dp[0] = grid[0][0]

        # Traverse each row
        for i in range(m):

            # Traverse each column
            for j in range(n):

                # Skip starting cell
                if i == 0 and j == 0:
                    continue

                # First row: move only from left
                elif i == 0:
                    dp[j] = grid[i][j] + dp[j-1]

                # First column: move only from top
                elif j == 0:
                    dp[j] = grid[i][j] + dp[j]

                # Choose minimum from top and left
                else:
                    dp[j] = grid[i][j] + min(
                        dp[j], dp[j-1]
                    )

        # Return minimum path sum
        return dp[n-1]

# Recurrence Relation:
# dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1])

# Base Case: dp[0][0] = grid[0][0]

# Core Concept: The core concept is to use Dynamic Programming with space optimization to find the minimum path sum from the top-left corner to the bottom-right corner of a grid. A person can move only right or down. The DP array stores the minimum sum required to reach each cell. For every cell, add its grid value to the minimum of the top and left values. The first row can only be reached from the left, while the first column can only be reached from above. Finally, return dp[n-1], which stores the minimum path sum.