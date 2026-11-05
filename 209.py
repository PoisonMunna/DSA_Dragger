# 678. Valid Parenthesis String

# Optimal Approach: Greedy (Low-High Range)
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def checkValidString(self, s):
        low = 0
        high = 0

        for char in s:
            if char == '(':
                low += 1
                high += 1

            elif char == ')':
                low -= 1
                high -= 1

            else:  # '*' can be '(', ')' or empty
                low -= 1
                high += 1

            # Maximum possible open count cannot be negative
            if high < 0:
                return False

            # Minimum possible open count cannot be negative
            low = max(low, 0)

        # A valid interpretation must end with zero open brackets
        return low == 0

# Use two variables, low and high, to track the minimum and maximum possible number of open parentheses. The * character can represent an opening bracket, closing bracket, or an empty string. If high becomes negative, the string is invalid; at the end, low must be zero.