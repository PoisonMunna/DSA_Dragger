# 279 – Perfect Squares

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(N × √N), Space: O(N)

class Solution(object):
    def numSquares(self, n):

        # Initialize DP array with infinity
        dp = [float('inf')] * (n + 1)

        # Base case
        dp[0] = 0

        # Traverse each number
        for i in range(1, n + 1):

            # Try all perfect squares
            j = 1

            while j * j <= i:

                # Update minimum number of squares
                dp[i] = min(
                    dp[i],
                    1 + dp[i - j*j]
                )

                j += 1

        # Return minimum number of perfect squares
        return dp[n]

# Recurrence Relation:
# dp[i] = 1 + min(dp[i - j*j])
# where j*j <= i

# Base Case: dp[0] = 0

# Core Concept: The core concept is to use Bottom-Up Dynamic Programming to find the minimum number of perfect square numbers whose sum equals n. Initialize a DP array with infinity because initially no minimum solution is known. Set dp[0] = 0 because zero requires no perfect squares. For every number from 1 to n, try all possible perfect squares less than or equal to that number. Update the DP value by taking the minimum between the current answer and one plus the DP value of the remaining number. Finally, return dp[n].