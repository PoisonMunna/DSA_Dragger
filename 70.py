# 3875. Construct Uniform Parity Array I

# Time Complexity: O(1) , Space Complexity: O(1)
# The optimal approach is odd even difference concept.

class Solution(object):
    def uniformArray(self, nums1):
        return True # always true

# The core concept is if all numbers are already the same parity, simply keep them as they are, if there is a mixture of odd and even numbers, for every element you can subtract an element of the opposite parity, making the result odd. Therefore, it is always possible.

# odd − even = odd
# even − odd = odd
# odd − odd = even
# even − even = even