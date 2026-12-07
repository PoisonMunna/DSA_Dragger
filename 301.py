# 115 – Distinct Subsequences

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(M*N), Space: O(N)

class Solution(object):
    def numDistinct(self, s, t):

        m, n = len(s), len(t)

        # Initialize DP array
        dp = [0] * (n + 1)

        # Base case: Empty target
        dp[0] = 1

        # Traverse source string
        for i in range(1, m + 1):

            # Reverse iteration
            for j in range(n, 0, -1):

                # Check character match
                if s[i - 1] == t[j - 1]:

                    # Include current character
                    dp[j] += dp[j - 1]

        return dp[n]


# Recurrence Relation:
# If s[i-1] == t[j-1]:
# dp[j] = dp[j] + dp[j-1]
#
# Otherwise:
# dp[j] remains unchanged.

# Base Case:
# dp[0] = 1
# Empty target can be formed in exactly one way.

# Core Concept: The core concept is to use Dynamic Programming with a 1D array to count the distinct subsequences of source string s that match target string t. When characters match, we have two choices: include the current character in the subsequence or skip it. When characters do not match, we can only skip the current character. Reverse iteration ensures that each source character is used only once in the current DP update. Finally, return dp[n].