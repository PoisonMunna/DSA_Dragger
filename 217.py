# 477 – Total Hamming Distance

# Optimal Approach: Bit Manipulation (Bit Counting)
# Complexity: Time: O(n), Space: O(1)

class Solution(object):
    def totalHammingDistance(self, nums):

        # Stores the total Hamming Distance
        total = 0

        # Check all 32 bit positions
        for i in range(32):

            # Count numbers having 1 at the current bit
            ones = 0

            for num in nums:

                # Check whether the ith bit is 1
                if num & (1 << i):
                    ones += 1

            # Remaining numbers have 0 at this bit
            zeros = len(nums) - ones

            # Different pairs at this bit position
            total += ones * zeros

        # Return total distance
        return total

# The core concept is bit counting at each binary position instead of comparing every pair of numbers. Count how many numbers have 1s and how many have 0s at each position. Multiply ones * zeros to calculate the different pairs and add them to get the total Hamming Distance.