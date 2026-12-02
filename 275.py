# 139 – Word Break

# Optimal Approach: Dynamic Programming + Hash Set
# Complexity: Time: O(N² × L) in the worst case, Space: O(N + K × L)

class Solution(object):
    def wordBreak(self, s, wordDict):

        # Convert the dictionary into a Hash Set
        words = set(wordDict)

        # Get the length of the input string
        n = len(s)

        # Initialize the DP array
        dp = [False] * (n + 1)

        # Base case: Empty string can be segmented
        dp[0] = True

        # Traverse all positions of the string
        for i in range(1, n + 1):

            # Check all possible previous positions
            for j in range(i):

                # Check whether previous substring is valid
                if dp[j] and s[j:i] in words:

                    # Mark the current position as valid
                    dp[i] = True

                    # Stop checking further positions
                    break

        # Return whether the complete string can be segmented
        return dp[n]

# Recurrence Relation: dp[i] = dp[j] and (s[j:i] in words)
# Base Case: dp[0] = True

# The core concept is to use Dynamic Programming and a Hash Set to determine whether a string can be segmented into valid dictionary words. First, convert the word dictionary into a Hash Set for efficient word lookup. Initialize a DP array where dp[i] represents whether the first i characters of the string can be segmented successfully, and set dp[0] = True as the base case. Then traverse each position and check all possible previous positions. If the previous substring is valid and the substring between the previous position and current position exists in the dictionary, mark the current position as True. Finally, return dp[n] to determine whether the entire string can be segmented.