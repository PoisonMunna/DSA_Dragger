# 213 – House Robber II

# Optimal Approach: Dynamic Programming (Space Optimization)
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def rob(self, nums):

        # Handle the case of only one house
        if len(nums) == 1:
            return nums[0]

        # Define a helper function for linear house robbery
        def robLinear(arr):

            # Initialize previous maximum amounts
            prev2 = 0
            prev1 = 0

            # Traverse all houses
            for num in arr:

                # Calculate maximum money by robbing or skipping
                curr = max(prev1, prev2 + num)

                # Update previous values
                prev2 = prev1
                prev1 = curr

            # Return maximum money for the given houses
            return prev1

        # Case 1: Rob houses from first to second-last
        case1 = robLinear(nums[:-1])

        # Case 2: Rob houses from second to last
        case2 = robLinear(nums[1:])

        # Return the maximum of both cases
        return max(case1, case2)


# Case 1 = Rob(nums[0:n-1])
# Case 2 = Rob(nums[1:n])
# max(Case 1 ,Case 2)

# Recurrence Relation: dp[i] = max(dp[i-1], dp[i-2]+nums[i])
# Base Case: dp[0] = nums[0]


# The core concept is to use Dynamic Programming with space optimization because the houses are arranged in a circle, meaning the first and last houses are adjacent and cannot both be robbed. To handle this circular arrangement, divide the problem into two independent cases. In the first case, consider all houses except the last house. In the second case, consider all houses except the first house. For each case, apply the House Robber approach by choosing the maximum between robbing the current house and skipping it. Finally, return the maximum result from both cases because at least one of the first or last houses must be excluded.