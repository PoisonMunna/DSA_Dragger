# 1049. Last Stone Weight II

# Optimal Approach: 1D Dynamic Programming (Subset Sum)
# Complexity: Time: O(N x S), Space: O(S)

class Solution:
    def lastStoneWeightII(self, stones):
        # Calculate total weight
        total = sum(stones)

        # We want one group as close as possible to half
        target = total // 2

        # dp[j] = whether sum j is achievable
        dp = [False] * (target + 1)
        dp[0] = True

        for stone in stones:

            # Reverse iteration for 0/1 Knapsack
            for j in range(target, stone - 1, -1):
                dp[j] = dp[j] or dp[j - stone]

        # Find the largest achievable sum <= target
        for j in range(target, -1, -1):
            if dp[j]:
                return total - 2 * j

        return 0

# Recurrence Relation:
# dp[j]=dp[j] or dp[j-stone]
# Base case: dp[0] = True
# Core Concept: The problem can be converted into dividing stones into two groups with minimum difference between their total weights.Let the total weight be total. We try to find a subset with sum as close as possible to total // 2.We use a 1D DP array where dp[j] indicates whether a subset with sum j is possible.