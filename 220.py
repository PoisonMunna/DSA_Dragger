# 371 – Sum of Two Integers

# Optimal Approach: Bit Manipulation (XOR + Carry)
# Complexity: Time: O(1), Space: O(1)

class Solution(object):
    def getSum(self, a, b):

        # Mask to keep the number within 32 bits
        mask = 0xffffffff

        # Repeat until there is no carry
        while b != 0:

            # Calculate carry using AND and left shift
            carry = (a & b) << 1

            # XOR calculates addition without carry
            a = (a ^ b) & mask

            # Update b with the carry
            b = carry & mask

        # If the result is a positive 32-bit integer
        if a <= 0x7fffffff:
            return a

        # Convert unsigned 32-bit result to negative integer
        return ~(a ^ mask)

# The core concept is performing addition without using + or - operators. XOR (^) calculates the sum without carry, while AND (&) identifies carry bits, which are shifted left by one position. Repeat until there is no carry left. Use a 32-bit mask to handle Python's integer representation correctly.