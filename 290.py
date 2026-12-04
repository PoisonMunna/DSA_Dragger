# 1155 – Number of Dice Rolls With Target Sum

# Optimal Approach: Dynamic Programming (Bottom-Up)
# Complexity: Time: O(N × K × Target), Space: O(Target)

class Solution(object):
    def numRollsToTarget(self, n, k, target):

        MOD = 10**9 + 7

        # Initialize DP array
        dp = [0] * (target + 1)

        # Base case: zero dice make sum zero
        dp[0] = 1

        # Process each dice
        for dice in range(n):

            # Initialize current DP array
            new_dp = [0] * (target + 1)

            # Try every possible sum
            for total in range(target + 1):

                # Try every face value
                for face in range(1, k + 1):

                    if total >= face:

                        new_dp[total] += dp[total - face]
                        new_dp[total] %= MOD

            # Update DP array
            dp = new_dp

        # Return number of ways
        return dp[target]

# Recurrence Relation:
# dp[d][t] = sum(dp[d-1][t-face])
# where 1 <= face <= k

# Base Case: dp[0][0] = 1

# Core Concept: The core concept is to use Dynamic Programming to calculate the number of ways to roll n dice, each having k faces, so that their total equals the given target. The DP array stores the number of ways to achieve each sum. Initially, dp[0] = 1 because there is one way to obtain a sum of zero using no dice. For every dice roll, try all possible face values and add the ways to form the remaining sum. A separate DP array is used for each dice iteration to ensure that each die is counted only once. Finally, return dp[target] modulo (10^9+7).