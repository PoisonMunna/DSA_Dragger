# 198 – House Robber

# Optimal Approach: Dynamic Programming (Space Optimization)
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def rob(self, nums):

        # Initialize the maximum money from previous houses
        prev2 = 0
        prev1 = 0

        # Traverse all houses
        for num in nums:

            # Calculate maximum money by robbing or skipping current house
            curr = max(prev1, prev2 + num)

            # Update previous values
            prev2 = prev1
            prev1 = curr

        # Return the maximum money that can be robbed
        return prev1

# Recurrence Relation: dp[i] = max(dp[i-1], dp[i-2]+nums[i])
# Base Case: dp[0] = nums[0]

# The core concept is to use Dynamic Programming with space optimization to maximize the amount of money robbed without robbing two adjacent houses. At each house, there are two choices: either rob the current house and add its money to the maximum amount obtained two houses before, or skip the current house and keep the maximum amount obtained from the previous house. Choose the maximum of these two possibilities and update the previous results after every iteration. By maintaining only two variables, the solution avoids using an additional DP array. Finally, return the maximum amount of money that can be robbed.