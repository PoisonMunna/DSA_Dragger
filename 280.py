# 62 – Unique Paths

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def uniquePaths(self, m, n):

        # Initialize the DP array with ones
        dp = [1] * n

        # Traverse each row
        for i in range(1, m):

            # Traverse each column
            for j in range(1, n):

                # Calculate paths from top and left
                dp[j] = dp[j] + dp[j - 1]

        # Return the total number of unique paths
        return dp[n - 1]

# Recurrence Relation: dp[i][j] = dp[i-1][j]+dp[i][j-1]
# Base Case: dp[0][j]=dp[i][0]=1

# The core concept is to use Dynamic Programming with space optimization to calculate the number of unique paths from the top-left corner to the bottom-right corner of a grid. A person can move only right or down, so the number of ways to reach a cell is the sum of the ways to reach the cell from above and from the left. Initialize the DP array with ones because every cell in the first row has only one possible path. Then traverse the remaining rows and columns, updating each position using the sum of its upper and left values. Finally, return dp[n-1], which contains the total number of unique paths to reach the destination.