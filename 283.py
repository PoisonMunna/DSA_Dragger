# 120 – Triangle

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(N²), Space: O(N)

class Solution(object):
    def minimumTotal(self, triangle):

        n = len(triangle)

        # Initialize DP array with last row
        dp = triangle[-1][:]

        # Traverse from second-last row to first row
        for i in range(n-2, -1, -1):

            # Traverse each element
            for j in range(len(triangle[i])):

                # Calculate minimum path sum
                dp[j] = triangle[i][j] + min(
                    dp[j],
                    dp[j+1]
                )

        # Return minimum path sum
        return dp[0]

# Recurrence Relation:
# dp[i][j] = triangle[i][j] + min(dp[i+1][j], dp[i+1][j+1])

# Base Case: dp[last row][j] = triangle[last row][j]

# Core Concept: The core concept is to use Bottom-Up Dynamic Programming with space optimization to find the minimum path sum from the top to the bottom of a triangle. Starting from the last row, initialize the DP array with its values. Then traverse upward row by row. For each element, add its value to the minimum of its two adjacent children in the next row. This process continues until the first row is reached. Finally, return dp[0], which contains the minimum path sum.