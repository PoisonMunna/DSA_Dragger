# 188 – Best Time to Buy and Sell Stock IV

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(N x K), Space: O(K
class Solution(object):
    def maxProfit(self, k, prices):

        n = len(prices)

        # Handle edge cases
        if n < 2 or k == 0:
            return 0

        # If k is large, unlimited transactions are possible
        if k >= n // 2:

            profit = 0

            # Collect every positive price difference
            for i in range(1, n):
                profit += max(0, prices[i] - prices[i - 1])

            return profit

        # Initialize DP arrays
        # buy[j] = Maximum profit after buying
        # sell[j] = Maximum profit after selling
        buy = [float('-inf')] * (k + 1)
        sell = [0] * (k + 1)

        # Traverse stock prices
        for price in prices:

            # Update each transaction state
            for j in range(1, k + 1):

                # State: Buying a stock
                # Use profit from previous transaction
                buy[j] = max(buy[j], sell[j - 1] - price)

                # State: Selling a stock
                sell[j] = max(sell[j], buy[j] + price)

        # Return maximum profit after at most k transactions
        return sell[k]


# Recurrence Relation:
# buy[i][j] = max(buy[i-1][j], sell[i-1][j-1] - price[i])
# sell[i][j] = max(sell[i-1][j], buy[i-1][j] + price[i])

# Base Case:
# buy[j] = -infinity
# sell[j] = 0

# Core Concept: The core concept is to use Dynamic Programming with k transaction states to maximize stock trading profit. The buy array tracks the maximum profit after buying a stock, while the sell array tracks the maximum profit after selling. For each price, update the buying and selling states for every transaction count. Buying uses the previous selling state, while selling uses the corresponding buying state. If k is sufficiently large, unlimited transactions are possible, so we collect all positive price differences. Finally, return sell[k].
