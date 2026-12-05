# 123 – Best Time to Buy and Sell Stock III

# Optimal Approach: Dynamic Programming + Four-State Optimization
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def maxProfit(self, prices):

        # Initialize four DP states
        buy1 = float('-inf')
        sell1 = 0

        buy2 = float('-inf')
        sell2 = 0

        # Traverse stock prices
        for price in prices:

            # State 1: First purchase
            # Either keep previous purchase or buy now
            buy1 = max(buy1, -price)

            # State 2: First sale
            # Either keep previous profit or sell now
            sell1 = max(sell1, buy1 + price)

            # State 3: Second purchase
            # Use profit earned from first transaction
            buy2 = max(buy2, sell1 - price)

            # State 4: Second sale
            # Either keep previous profit or sell now
            sell2 = max(sell2, buy2 + price)

        # Return maximum profit after at most two transactions
        return sell2


# Recurrence Relation:
# buy1[i] = max(buy1[i-1], -price[i])
# sell1[i] = max(sell1[i-1], buy1[i-1] + price[i])
# buy2[i] = max(buy2[i-1], sell1[i-1] - price[i])
# sell2[i] = max(sell2[i-1], buy2[i-1] + price[i])

# Base Case:
# buy1 = -infinity
# sell1 = 0
# buy2 = -infinity
# sell2 = 0

# Core Concept: The core concept is to use Dynamic Programming with four optimized states to maximize profit from at most two stock transactions. buy1 represents the first purchase, sell1 represents the first sale, buy2 represents the second purchase, and sell2 represents the second sale. For every price, update these four states to find the maximum possible profit. The second purchase uses the profit earned from the first sale. Finally, return sell2.
