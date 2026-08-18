# 41. First Missing Positive

# Time Complexity: O(n), Space Complexity: O(1)
# The optimized approach is to use the input array itself to store the presence of numbers in the range [1, n] by placing each number at its corresponding index.

class Solution(object):
    def firstMissingPositive(self, nums):
        n=len(nums)

        for i in range(n):
            while 1<= nums[i] <=n and nums[nums[i]-1]!=nums[i]: # Check the current number is in the range [1, n] and also already not in its correct position
                nums[nums[i]-1],nums[i] = nums[i],nums[nums[i]-1] #Swap the current number with the number at its correct position.
        
        for i in range(n):
            if nums[i]!=i+1: # If the number at index i is not equal to i+1, then i+1 is the first missing positive integer.
                return i+1
        return n+1

# The core concept of this approach is to iterate through the input array and place each number in its correct position (i.e., the number 1 should be at index 0, the number 2 should be at index 1, and so on). After rearranging the numbers, we iterate through the array again to find the first index where the number is not equal to its index + 1. This index + 1 will be the first missing positive integer. If all numbers are in their correct positions, then the first missing positive integer will be n + 1.