# 714 – Best Time to Buy and Sell Stock with Transaction Fee

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def maxProfit(self, prices, fee):

        # Initialize two DP states
        cash = 0
        hold = -prices[0]

        # Traverse stock prices
        for price in prices[1:]:

            # Store previous cash state
            prev_cash = cash

            # State: Not holding a stock
            # Either keep cash or sell the stock
            cash = max(cash, hold + price - fee)

            # State: Holding a stock
            # Either continue holding or buy a new stock
            hold = max(hold, prev_cash - price)

        # Return maximum profit without holding stock
        return cash


# Recurrence Relation:
# cash[i] = max(cash[i-1], hold[i-1] + price[i] - fee)
# hold[i] = max(hold[i-1], cash[i-1] - price[i])

# Base Case:
# cash = 0
# hold = -prices[0]

# Core Concept: The core concept is to use Dynamic Programming with two states to maximize stock trading profit while paying a transaction fee. cash represents maximum profit without holding a stock, while hold represents maximum profit while holding a stock. For each price, update both states using their previous values. Selling subtracts the transaction fee, while buying reduces the available profit by the stock price. Finally, return cash as the maximum completed profit.
