# 377 – Combination Sum IV

# Optimal Approach: Dynamic Programming (Bottom-Up)
# Complexity: Time: O(N × Target), Space: O(Target)

class Solution(object):
    def combinationSum4(self, nums, target):

        # Initialize DP array with zeros
        dp = [0] * (target + 1)

        # Base case
        dp[0] = 1

        # Traverse each target sum
        for i in range(1, target + 1):

            # Try every number
            for num in nums:

                # Check if number can contribute
                if i >= num:

                    # Count possible combinations
                    dp[i] += dp[i - num]

        # Return total number of combinations
        return dp[target]

# Recurrence Relation:
# dp[i] = sum(dp[i-num]) for num <= i

# Base Case: dp[0] = 1

# Core Concept: The core concept is to use Dynamic Programming (Bottom-Up) to count the total number of combinations that add up to the given target. The DP array stores the number of ways to form each sum from 0 to the target. Initialize dp[0] = 1 because there is exactly one way to form zero: by choosing no elements. Traverse each target sum and try every number in the given array. If the number is less than or equal to the current target sum, add the number of ways to form the remaining sum (i - num). Since the outer loop iterates over target sums, different orders are counted as different combinations. Finally, return dp[target].