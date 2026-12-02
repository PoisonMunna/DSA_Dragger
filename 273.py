# 322 – Coin Change

# Optimal Approach: Dynamic Programming (Bottom-Up)
# Complexity: Time: O(N × M), Space: O(N)

class Solution(object):
    def coinChange(self, coins, amount):

        # Initialize DP array with infinity
        dp = [float('inf')] * (amount + 1)

        # Base case: Zero coins are needed for amount zero
        dp[0] = 0

        # Traverse all amounts from 1 to target amount
        for i in range(1, amount + 1):

            # Try every available coin
            for coin in coins:

                # Check whether the coin can be used
                if i >= coin:

                    # Calculate minimum coins required
                    dp[i] = min(dp[i], dp[i - coin] + 1)

        # Return -1 if the amount cannot be formed
        if dp[amount] == float('inf'):
            return -1

        # Return the minimum number of coins
        return dp[amount]

# Recurrence Relation: (dp[i] = min(dp[i], dp[i-c]+1))
# Base Case: dp[0] = 0

# The core concept is to use Bottom-Up Dynamic Programming to find the minimum number of coins required to make the given amount. First, initialize a DP array with infinity because initially no amount can be formed, and set dp[0] = 0 because zero coins are required to make amount zero. Then iterate through every amount from 1 to the target amount and try all available coins. If a coin can be used, update the current DP value by taking the minimum between the existing value and the number of coins required for the remaining amount plus one. Finally, return the minimum number of coins if the amount is possible; otherwise, return -1.