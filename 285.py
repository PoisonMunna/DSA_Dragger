# 416 – Partition Equal Subset Sum

# Optimal Approach: Dynamic Programming (0/1 Knapsack) + Space Optimization
# Complexity: Time: O(N × S), Space: O(S)

class Solution(object):
    def canPartition(self, nums):

        total = sum(nums)

        # If total sum is odd, partition is impossible
        if total % 2 != 0:
            return False

        target = total // 2

        # Initialize DP array
        dp = [False] * (target + 1)
        dp[0] = True

        # Traverse each number
        for num in nums:

            # Traverse backwards to avoid reusing elements
            for j in range(target, num - 1, -1):

                # Check if current sum is possible
                dp[j] = dp[j] or dp[j-num]

        # Return whether target sum is possible
        return dp[target]

# Recurrence Relation:
# dp[j] = dp[j] or dp[j-num]

# Base Case: dp[0] = True

# Core Concept: The core concept is to use Dynamic Programming with space optimization to determine whether an array can be divided into two subsets having equal sums. First, calculate the total sum. If it is odd, equal partitioning is impossible. Otherwise, the target sum is half of the total. Use a one-dimensional DP array where dp[j] indicates whether a subset with sum j is possible. For every number, traverse the DP array backwards and update whether the current sum can be achieved. Finally, return dp[target].