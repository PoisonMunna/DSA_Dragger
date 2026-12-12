# 50: Pow(x, n)

# Optimal Approach: Binary Exponentiation
# Complexity: Time: (O(log n)), Space: (O(1))

class Solution:
    def myPow(self, x, n):

        # Handle negative exponent
        if n < 0:
            x = 1 / x
            n = -n

        result = 1

        # Binary exponentiation
        while n > 0:

            if n % 2 == 1:
                result *= x

            x *= x
            n //= 2

        return result

# Core Concept: Instead of multiplying x repeatedly, use binary exponentiation. Square x at every step and divide the exponent by 2. If the exponent is odd, multiply the current result by x. Negative powers are handled using the reciprocal.