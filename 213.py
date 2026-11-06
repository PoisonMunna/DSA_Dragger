# 191. Number of 1 Bits

# Optimal Approach: Bits Manipulataion
# Complexity: Time: O(k), where k is the number of set bits, Space: O(1)

class Solution:
    def hammingWeight(self, n):
        count = 0  # Initialize count to 0

        while n:  # Run until n becomes 0
            n = n & (n - 1)  # Remove the rightmost set bit (1)
            count += 1  # Increment count for each removed 1

        return count  # Return total number of set bits

# The main concept is Bit Manipulation. The expression n & (n - 1) removes the rightmost set bit (1) from the binary representation of a number. We repeat this operation until n becomes 0, counting each removed bit. The final count gives the total number of 1s in the binary representation.