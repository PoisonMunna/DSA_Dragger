# 494. Target Sum

# Optimal Approach: 1D Dynamic Programming (Subset Sum Counting)
# Complexity: Time: O(N x P) where (P=(total+target)/2., Space: O(P)

class Solution:
    def findTargetSumWays(self, nums, target):
        total = sum(nums)

        # Check if target is achievable
        if abs(target) > total:
            return 0

        # Check whether subset transformation is possible
        if (total + target) % 2 != 0:
            return 0

        # Convert target sum into subset sum
        subset = (total + target) // 2

        # dp[j] = number of ways to achieve sum j
        dp = [0] * (subset + 1)
        dp[0] = 1

        for num in nums:

            # Reverse iteration to avoid reusing elements
            for j in range(subset, num - 1, -1):
                dp[j] += dp[j - num]

        return dp[subset]

# Recurrence Relation:
# dp[j]=dp[j] + dp[j-num]
# Base case: dp[0] = 1

# Core Concept:
# Every number can be assigned either a positive or negative sign. We divide the numbers into two groups:
# - Positive group with sum P.
# - Negative group with sum N.
