# 309 – Best Time to Buy and Sell Stock with Cooldown

# Optimal Approach: Dynamic Programming + Space Optimization
# Complexity: Time: O(N), Space: O(1)

class Solution(object):
    def maxProfit(self, prices):

        # Initialize three DP states
        hold = float('-inf')
        sold = 0
        rest = 0

        # Traverse stock prices
        for price in prices:

            # Store previous states
            prev_hold = hold
            prev_sold = sold
            prev_rest = rest

            # State: Holding a stock
            hold = max(prev_hold, prev_rest - price)

            # State: Selling a stock
            sold = prev_hold + price

            # State: Resting or cooldown
            rest = max(prev_rest, prev_sold)

        # Return maximum profit
        return max(sold, rest)

# Recurrence Relation:
# hold[i] = max(hold[i-1], rest[i-1] - price[i])
# sold[i] = hold[i-1] + price[i]
# rest[i] = max(rest[i-1], sold[i-1])

# Base Case:
# hold = -infinity
# sold = 0
# rest = 0

# Core Concept: The core concept is to use Dynamic Programming with constant space to maximize stock trading profit when a one-day cooldown is required after selling a stock. Three states are maintained: hold represents the maximum profit while holding a stock, sold represents the profit after selling a stock on the current day, and rest represents the profit while not holding a stock and not selling on the current day. For each price, update these states using their previous values. Buying is allowed only from the resting state, which ensures the cooldown rule is followed. Finally, return the maximum of sold and rest.