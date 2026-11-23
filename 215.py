# 190 – Reverse Bits

# Optimal Approach: Bit Manipulation (Bit Shifting)
# Complexity: Time: O(1), Space: O(1)

class Solution(object):
    def reverseBits(self, n):

        # Stores the reversed binary number
        result = 0

        # A 32-bit integer has exactly 32 bits
        for i in range(32):

            # Extract the last bit of n
            bit = n & 1

            # Shift result left to make space for the new bit
            result = result << 1

            # Add the extracted bit to result using OR
            result = result | bit

            # Remove the last bit from n
            n = n >> 1

        # Return the reversed 32-bit number
        return result

# The core concept is to reverse the 32-bit binary representation of a number. Extract the last bit using n & 1, shift the result left, and add the extracted bit using OR (|). Repeat this process 32 times to get the reversed number.