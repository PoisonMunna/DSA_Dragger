# 231. Power of Two

# Time Complexity: O(1) , Space Complexity: O(1)
# The optimized approach is to use bit manipulation.
class Solution(object):
    def isPowerOfTwo(self, n):
        return ((n & n-1) == 0) and n>0 

# Core concept of this approach is to use bit manipulation to check if a number is a power of two. A power of two has exactly one bit set in its binary representation. By performing a bitwise AND operation between the number and one less than the number (n & (n-1)), we can determine if there is only one bit set. If the result is zero and the number is greater than zero, then it is a power of two.

# Example:
# For n = 8 (which is 1000 in binary), n-1 = 7 (which is 0111 in binary). The bitwise AND operation (1000 & 0111) results in 0000, which is zero, indicating that 8 is a power of two.

# Note: The and operation between a power of two and one less than that power of two will always yield zero, as the binary representation of a power of two has only one bit set, and all bits to the right of that bit are zero.

# like: 2 (10 in binary) & 1 (01 in binary) = 0
# like: 4 (100 in binary) & 3 (011 in binary) = 0
# like: 8 (1000 in binary) & 7 (0111 in binary) = 0