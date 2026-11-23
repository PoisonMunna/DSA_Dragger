# 461 – Hamming Distance

# Optimal Approach: Bit Manipulation (XOR + Bit Counting)
# Complexity: Time: O(1), Space: O(1)

class Solution(object):
    def hammingDistance(self, x, y):

        # XOR gives 1 where bits are different
        n = x ^ y

        # Counts the number of different bits
        count = 0

        # Continue until all bits become 0
        while n:

            # Check whether the last bit is 1
            if n & 1:
                count += 1

            # Remove the last bit
            n = n >> 1

        # Return the total different bits
        return count

# The core concept is XOR (^), which identifies positions where two numbers have different bits. XOR the two numbers, then count the number of set bits (1s) using AND (& 1) and right shift (>>). The total count is the Hamming Distance.