# 136. Single Number

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimized approach is to use bit manipulation.
class Solution(object):
    def singleNumber(self, nums):
        x=0  # XOR universal identity is 0. 0 ^ a = a.
        for num in nums:
            x^=num
        return x

# Core concept of this approach is to use bit manipulation to find the single number in the array. The XOR operation has a property that a number XORed with itself results in 0 (a ^ a = 0) and a number XORed with 0 results in the number itself (a ^ 0 = a). By XORing all the numbers in the array, the duplicate numbers will cancel each other out, leaving only the single number. 