# 268. Missing Number

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimized approach is to use the XOR operation to find the missing number in the array.
class Solution(object):
    def missingNumber(self, nums):
        n = len(nums)
        ans = n # Add the length of the array to the answer value since the missing number can be n as well.

        for i in range(n):
            ans ^= i # Add from 0 to n-1 to the answer value using XOR operation
            ans ^= nums[i] # Add all the numbers in the given array to the answer value using XOR operation

        return ans

# Core concept of this approach is to use the XOR operation to find the missing number in the array. The idea is to XOR all the numbers from 0 to n and XOR all the numbers in the given array. The result will be the missing number since all the other numbers will cancel each other out. This approach has a time complexity of O(n) and a space complexity of O(1).