# 485. Find Maximum Consecutive Ones

# Time Complexity: O(n), Space Complexity: O(1)
# The optimized approach is to iterate through the array and keep track of the current count of consecutive ones and the maximum count found so far.

class Solution:
    def findMaxConsecutiveOnes(self,nums):
        current = 0
        maximum = 0

        for num in nums:
            if num == 1:
                current += 1
            else:
                maximum = max(maximum, current)
                current = 0

        return max(maximum, current)

# Core concept of this approach is to iterate through the array and keep track of the current count of consecutive ones and the maximum count found so far. If we encounter a 1, we increment the current count. If we encounter a 0, we update the maximum count if the current count is greater than the maximum count and reset the current count to 0. Finally, we return the maximum of the maximum count and the current count to account for cases where the array ends with a 1. This approach has a time complexity of O(n) and a space complexity of O(1).