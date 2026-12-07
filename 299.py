# 91 – Decode Ways

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def numDecodings(self, s):

        # Base case
        if not s or s[0] == '0':
            return 0

        # Initialize DP states
        prev2 = 1
        prev1 = 1

        # Traverse string
        for i in range(1, len(s)):

            curr = 0

            # Single digit decoding
            if s[i] != '0':
                curr += prev1

            # Two digit decoding
            num = int(s[i - 1:i + 1])

            if 10 <= num <= 26:
                curr += prev2

            # Update previous states
            prev2 = prev1
            prev1 = curr

        return prev1


# Recurrence Relation:
# dp[i] = dp[i-1] + dp[i-2]
# Include dp[i-1] if current digit is 1-9.
# Include dp[i-2] if last two digits are 10-26.

# Base Case:
# dp[0] = 1
# dp[1] = 1 if first digit is not zero.

# Core Concept: The core concept is to use Dynamic Programming with two previous states to count the possible ways of decoding a string. At every position, we can decode a single digit if it is between 1 and 9, or two digits if they form a number between 10 and 26. prev1 stores the number of ways to decode the previous substring, while prev2 stores the number of ways to decode the substring before that. Finally, return prev1.