# 70 – Climbing Stairs

# Optimal Approach: Dynamic Programming (Space Optimization)
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def climbStairs(self, n):

        # Initialize the first two climbing possibilities
        prev1 = 1
        prev2 = 1

        # Calculate the number of ways for each step
        for i in range(2, n + 1):

            # Calculate current ways using previous two steps
            curr = prev1 + prev2

            # Update previous values
            prev2 = prev1
            prev1 = curr

        # Return the total number of ways
        return prev1

# Recurrence Relation: dp[n] = dp[n-1] + dp[n-2]
# Base Case: dp[0] = 1, dp[1] = 1

# The core concept is to use Dynamic Programming with space optimization to calculate the number of distinct ways to reach the top of the staircase. At each step, a person can climb either one or two stairs, so the total number of ways to reach the current step is the sum of the ways to reach the previous two steps. Initialize both previous values as 1 and iteratively calculate the current number of ways. Update the previous variables after every iteration instead of storing all results in an array. Finally, return the number of ways to reach the nth step.