# 338. Counting Bits

# Optimal Approach: Bits Manipulataion
# Complexity: Time: O(n), Space: O(n)

class Solution:
    def countBits(self, n):
        dp = [0] * (n + 1)  # Initialize array with zeros

        for i in range(1, n + 1):
            dp[i] = dp[i >> 1] + (i & 1)  # Count set bits

        return dp

# The main concept is Dynamic Programming with Bit Manipulation. We use the previously calculated result of i >> 1 (number divided by 2) and add i & 1 to check whether the last binary bit is 1 or 0. This helps calculate the number of set bits for each number without counting them from scratch.