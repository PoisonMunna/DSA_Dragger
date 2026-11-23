# 201 – Bitwise AND of Numbers Range

# Optimal Approach: Bit Manipulation (Common Prefix)
# Complexity: Time: O(log n), Space: O(1)

class Solution(object):
    def rangeBitwiseAnd(self, left, right):

        # Counts how many positions we shift
        shift = 0

        # Find the common binary prefix
        while left != right:

            # Remove the last bit from both numbers
            left = left >> 1
            right = right >> 1

            # Increase shift count
            shift += 1

        # Restore the common prefix to its original position
        return left << shift

# The core concept is finding the common binary prefix of the left and right numbers. Right-shift both numbers until they become equal, counting the number of shifts. Finally, left-shift the common prefix back to its original position to get the range AND result.