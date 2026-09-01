# 260. Single Number III

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is XOR + bit separation.

class Solution:
    def singleNumber(self, nums):
        xor_all = 0 # Initialize

        # XOR all numbers
        for num in nums:
            xor_all ^= num 

        # Get rightmost bit where the two unique numbers differ
        diff_bit = xor_all & -xor_all # -xor_all in 2nd compliment of xor_all

        # Starting initialize with 0 both
        a = 0
        b = 0

        # Divide numbers into two groups
        # One group give totally 0 and other group give some value for and-operation
        for num in nums: 
            if num & diff_bit: 
                a ^= num
            else:
                b ^= num

        return [a, b]

# The core concept is to use XOR to cancel all duplicate numbers, leaving a ^ b, where a and b are the two unique numbers. From a ^ b, we find a bit where a and b are different using xor_all & -xor_all. We then use that bit to divide all numbers into two groups, ensuring the two unique numbers go into different groups while duplicates stay together. Finally, XOR each group separately to get the two unique numbers.