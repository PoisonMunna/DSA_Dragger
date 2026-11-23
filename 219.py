# 89 – Gray Code

# Optimal Approach: Bit Manipulation (XOR + Right Shift)
# Complexity: Time: O(2^n), Space: O(2^n)

class Solution(object):
    def grayCode(self, n):

        # Stores all Gray Code numbers
        result = []

        # Generate 2^n numbers
        for i in range(1 << n):

            # Gray Code formula
            gray = i ^ (i >> 1)

            # Add Gray Code number to result
            result.append(gray)

        # Return the Gray Code sequence
        return result

# The core concept is generating a sequence in which only one bit changes between consecutive numbers. Use the formula i ^ (i >> 1), where XOR combines the original number with its right-shifted version. Generate all 2^n values and store them in a list.