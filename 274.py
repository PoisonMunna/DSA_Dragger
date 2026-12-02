# 518 – Coin Change II

# Optimal Approach: Dynamic Programming (Unbounded Knapsack)
# Complexity: Time: O(N × M), Space: O(M)

class Solution(object):
    def change(self, amount, coins):

        # Initialize DP array with zeros
        dp = [0] * (amount + 1)

        # Base case: One way to make amount zero
        dp[0] = 1

        # Traverse all available coins
        for coin in coins:

            # Traverse amounts in increasing order
            for i in range(coin, amount + 1):

                # Add combinations using the current coin
                dp[i] += dp[i - coin]

        # Return total number of combinations
        return dp[amount]

# Recurrence Relation: dp[i] += dp[i-c]
# Base Case: dp[0] = 1

# The core concept is to use Unbounded Knapsack Dynamic Programming to count the number of different combinations that make the given amount. First, initialize a DP array with zeros and set dp[0] = 1 because there is exactly one way to make amount zero, which is using no coins. Then traverse each available coin and update all amounts from the coin value to the target amount. For every amount, add the number of ways to form the remaining amount after using the current coin. Traverse amounts in increasing order so that the same coin can be used multiple times. Processing coins in the outer loop ensures that different arrangements of the same combination are not counted separately. Finally, return dp[amount].