# 1143 – Longest Common Subsequence

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def longestCommonSubsequence(self, text1, text2):

        # Get the lengths of both strings
        m = len(text1)
        n = len(text2)

        # Initialize the DP array with zeros
        dp = [0] * (n + 1)

        # Traverse each character of the first string
        for i in range(1, m + 1):

            # Store the previous diagonal value
            prev = 0

            # Traverse each character of the second string
            for j in range(1, n + 1):

                # Store the current DP value
                temp = dp[j]

                # Check whether characters are equal
                if text1[i - 1] == text2[j - 1]:

                    # Add one to the previous diagonal value
                    dp[j] = prev + 1

                else:

                    # Take the maximum of left and upper values
                    dp[j] = max(dp[j], dp[j - 1])

                # Update the previous diagonal value
                prev = temp

        # Return the longest common subsequence length
        return dp[n]

# Recurrence Relation: Match :1+dp[i-1][j-1], Else: max(dp[i-1][j],dp[i][j-1])
# Base Case: dp[0][j]=dp[i][0]=0

# The core concept is to use Dynamic Programming to find the longest subsequence common to both strings. First, initialize a DP array with zeros, where dp[j] represents the LCS length for the processed part of the first string and the first j characters of the second string. Traverse both strings character by character. If the current characters match, add one to the previous diagonal value because the matching character extends the common subsequence. Otherwise, take the maximum of the upper and left DP values. Use a temporary variable to preserve the previous diagonal value while updating the array in place. Finally, return dp[n], which contains the length of the longest common subsequence.