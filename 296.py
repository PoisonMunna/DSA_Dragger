# 474. Ones and Zeroes

# Optimal Approach: 2D Dynamic Programming (0/1 Knapsack)
# Complexity: Time: O(L x m x n), Space: O(m x n)

class Solution:
    def findMaxForm(self, strs, m, n):
        # dp[i][j] = maximum strings using at most i zeros and j ones
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for s in strs:
            zeros = s.count('0')
            ones = s.count('1')

            # Reverse iteration to use each string only once
            for i in range(m, zeros - 1, -1):
                for j in range(n, ones - 1, -1):

                    dp[i][j] = max(
                        dp[i][j],
                        1 + dp[i - zeros][j - ones]
                    )

        return dp[m][n]

# Recurrence Relation:
# dp[i][j]=max(dp[i][j],1+dp[i-z][j-o])
# z and o represent the number of zeros and ones in the current string
# Base case: dp[0][0] = 0

# Core Concept: This problem follows the 0/1 Knapsack pattern. Each string has a cost in terms of zeros and ones. We maintain a 2D DP array where dp[i][j] represents the maximum number of strings that can be formed using at most i zeros and j ones.