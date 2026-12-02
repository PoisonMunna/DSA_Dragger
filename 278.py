# 72 – Edit Distance

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def minDistance(self, word1, word2):

        # Get the lengths of both strings
        m = len(word1)
        n = len(word2)

        # Initialize the DP array
        dp = list(range(n + 1))

        # Traverse each character of the first string
        for i in range(1, m + 1):

            # Store the previous diagonal value
            prev = dp[0]

            # Update the first column
            dp[0] = i

            # Traverse each character of the second string
            for j in range(1, n + 1):

                # Store the current DP value
                temp = dp[j]

                # Check whether characters are equal
                if word1[i - 1] == word2[j - 1]:

                    # No operation is required
                    dp[j] = prev

                else:

                    # Calculate insert, delete and replace operations
                    dp[j] = 1 + min(
                        dp[j],       # Delete
                        dp[j - 1],   # Insert
                        prev         # Replace
                    )

                # Update the previous diagonal value
                prev = temp

        # Return the minimum edit distance
        return dp[n]

# Recurrence Relation: Match :1+dp[i-1][j-1], Else: min(delete,insert,replace)
# Base Case: dp[i][0]=i, dp[0][j]=j

# The core concept is to use Dynamic Programming to find the minimum number of operations required to convert one string into another. The three allowed operations are insertion, deletion and replacement. First, initialize a DP array where dp[j] represents the minimum operations required to convert the processed part of word1 into the first j characters of word2. If the current characters match, no additional operation is required, so use the previous diagonal value. Otherwise, take the minimum among deletion, insertion and replacement, and add one operation. Maintain the previous diagonal value using a temporary variable to optimize space. Finally, return dp[n], which represents the minimum edit distance between both strings.