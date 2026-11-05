# 1221. Split a String in Balanced Strings

# Optimal Approach: Greedy + Balance Counter
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def balancedStringSplit(self, s):
        balance = 0
        count = 0

        for char in s:
            # Increase for L and decrease for R
            if char == 'L':
                balance += 1
            else:
                balance -= 1

            # A balanced substring is found
            if balance == 0:
                count += 1

        return count

# Maintain a balance counter while traversing the string. Increase it for L and decrease it for R. Whenever the balance becomes zero, a balanced substring is completed, so increment the answer.