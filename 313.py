# 7: Reverse Integer

# Optimal Approach: Mathematical Digit Extraction
# Complexity: Time: \(O(log |x|)), Space: (O(1))

class Solution:
    def reverse(self, x):

        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        sign = -1 if x < 0 else 1
        x = abs(x)

        result = 0

        while x > 0:

            digit = x % 10

            result = result * 10 + digit

            x //= 10

        result *= sign

        # Check 32-bit signed integer range
        if result < INT_MIN or result > INT_MAX:
            return 0

        return result

# Core Concept: Extract the last digit using modulo 10 and append it to the reversed number by multiplying the result by 10. Remove the last digit using integer division. Finally, check the 32-bit signed integer range.