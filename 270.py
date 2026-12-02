# 746 – Min Cost Climbing Stairs

# Optimal Approach: Dynamic Programming (Space Optimization)
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def minCostClimbingStairs(self, cost):

        # Initialize the minimum costs for the first two positions
        prev2 = 0
        prev1 = 0

        # Traverse all stair positions
        for i in range(2, len(cost) + 1):

            # Calculate the minimum cost to reach current position
            curr = min(prev1 + cost[i - 1],
                       prev2 + cost[i - 2])

            # Update previous values
            prev2 = prev1
            prev1 = curr

        # Return the minimum total cost
        return prev1

# Recurrence Relation: dp[i] = min(dp[i-1]+cost[i-1], dp[i-2]+cost[i-2])
# Base Case: dp[0] = 0, dp[1] = 0

# The core concept is to use Dynamic Programming with space optimization to find the minimum cost required to reach the top of the staircase. At every position, a person can reach it either from one step below or two steps below. Therefore, calculate the minimum cost by taking the smaller value between the cost of reaching the previous step and the cost of reaching two steps before. Maintain only two previous results instead of using an entire DP array. Finally, return the minimum cost required to reach the top.