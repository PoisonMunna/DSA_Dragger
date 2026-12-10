# Problem 202: Happy Number

# Optimal Approach: Hash Set and Cycle Detection
# Complexity: Time: O(log n), Space: O(1)

class Solution:
    def isHappy(self, n):

        # Store previously visited numbers
        seen = set()

        # Continue until 1 or a repeated number appears
        while n != 1 and n not in seen:

            seen.add(n)
            total = 0

            # Calculate sum of squares of digits
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10

            n = total

        # Happy if the sequence reaches 1
        return n == 1

# Core Concept: A happy number repeatedly replaces itself with the sum of squares of its digits.If the sequence reaches 1, the number is happy. Otherwise, it eventually enters a repeating cycle. A Hash Set stores previously visited numbers so we can detect that cycle and stop.