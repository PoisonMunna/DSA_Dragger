# 97 – Interleaving String

# Optimal Approach: Dynamic Programming (Bottom-Up) + Space Optimization
# Complexity: Time: O(M × N), Space: O(N)

class Solution(object):
    def isInterleave(self, s1, s2, s3):

        # Get the lengths of all three strings
        m = len(s1)
        n = len(s2)

        # Check whether the lengths are compatible
        if m + n != len(s3):
            return False

        # Initialize the DP array
        dp = [False] * (n + 1)

        # Base case: Empty strings form an empty string
        dp[0] = True

        # Initialize the first row using s2
        for j in range(1, n + 1):
            dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]

        # Traverse characters of the first string
        for i in range(1, m + 1):

            # Update the first column using s1
            dp[0] = dp[0] and s1[i - 1] == s3[i - 1]

            # Traverse characters of the second string
            for j in range(1, n + 1):

                # Get the current character from s3
                k = i + j - 1

                # Check whether the character comes from s1
                from_s1 = dp[j] and s1[i - 1] == s3[k]

                # Check whether the character comes from s2
                from_s2 = dp[j - 1] and s2[j - 1] == s3[k]

                # Update the current DP value
                dp[j] = from_s1 or from_s2

        # Return whether s3 is an interleaving of s1 and s2
        return dp[n]

# Recurrence Relation: dp[i][j]= fromS1 or fromS2
# Base Case: dp[i][0]=i, dp[0][0]=True

# The core concept is to use Dynamic Programming to determine whether s3 can be formed by interleaving s1 and s2 while maintaining the original character order of both strings. First, check whether the combined lengths of s1 and s2 equal the length of s3; otherwise, return False. Initialize a DP array where dp[j] represents whether the processed characters of s1 and the first j characters of s2 can form the corresponding prefix of s3. At each position, check whether the current character of s3 can come from s1 or s2. If either possibility is valid, update the current DP value to True. Use the upper and left DP values to maintain the required order while optimizing space. Finally, return dp[n].