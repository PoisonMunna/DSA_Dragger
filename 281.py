# 63 – Unique Paths II

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):

        m, n = len(obstacleGrid), len(obstacleGrid[0])

        # Initialize the DP array
        dp = [0] * n

        # Initialize starting position
        dp[0] = 1 if obstacleGrid[0][0] == 0 else 0

        # Traverse each row
        for i in range(m):

            # Traverse each column
            for j in range(n):

                # If obstacle is present, paths become zero
                if obstacleGrid[i][j] == 1:
                    dp[j] = 0

                # Calculate paths from top and left
                elif j > 0:
                    dp[j] = dp[j] + dp[j - 1]

        # Return total unique paths
        return dp[n - 1]

# Recurrence Relation:
# dp[i][j] = 0                         if obstacle
# dp[i][j] = dp[i-1][j]+dp[i][j-1]    otherwise

# Base Case: dp[0][0] = 1 if starting cell is not blocked

# Core Concept: The core concept is to use Dynamic Programming with space optimization to calculate the number of unique paths while avoiding obstacles. A person can move only right or down. If a cell contains an obstacle (1), its path count becomes zero. Otherwise, the number of ways to reach a cell is the sum of paths from above and the left. Initialize a one-dimensional DP array with zeros and update it while traversing the grid. Finally, return dp[n-1], which contains the total number of unique paths to reach the destination.