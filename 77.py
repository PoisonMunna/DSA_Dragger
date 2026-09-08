# 121. Best Time to Buy and Sell Stock

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is track the minimum price seen so far and maximize current_price - minimum_price in one pass.

class Solution:
    def maxProfit(self, prices):
        min_price = float('inf')
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price) # find min
            max_profit = max(max_profit, price - min_price) # find profit

        return max_profit

# The core is to traverse the array once and keep the minimum price seen so far. For each price, calculate price - min_price as the possible profit.Keep updating the maximum profit.