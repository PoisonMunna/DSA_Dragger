# 977. Squares of a Sorted Array

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is to use the two-pointer approach.

class Solution:
    def sortedSquares(self, nums):
        n = len(nums) # length of array
        result = [0] * n  # result container

        left = 0  # left pointer
        right = n - 1  # right pointer

        for i in range(n - 1, -1, -1): # fill value from last of array 
            if abs(nums[left]) > abs(nums[right]): 
                result[i] = nums[left] * nums[left]
                left += 1
            else:
                result[i] = nums[right] * nums[right]
                right -= 1

        return result

# The core concept is the largest square will always come from either the leftmost negative number or the rightmost positive number. We keep one pointer at the beginning and one at the end, compare their absolute values, and take the larger one. Since we are finding the largest square first, we place it at the end of the result array and move that pointer inward. We continue this process until all elements are processed. This allows us to solve the problem in O(n) time instead of squaring all elements and sorting them in O(n log n).
