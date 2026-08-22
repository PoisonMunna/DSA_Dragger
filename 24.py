# 448. Find All Numbers Disappeared in an Array

# Time Complexity: O(n), Space Complexity: O(1)
# The optimized approach is to iterate through the array and use the values as indices to mark the presence of elements. If we encounter a positive value at the index corresponding to the current element, it means that element is missing, and we add it to the result list.

class Solution:
    def findDisappearedNumbers(self, nums):
        for num in nums:
            index = abs(num) - 1 # Use the absolute value of the current number minus 1 as the index to mark the presence of the element in the array.
            nums[index] = -abs(nums[index]) # If the value at the index is positive, we mark it as seen by negating the value at that index.

        result = []

        for i in range(len(nums)):
            if nums[i] > 0: # If the value at the index is positive, it means that index + 1 is missing from the array, so we add it to the result list.
                result.append(i + 1) # Add the missing number to the result list.

        return result

# Core concept of this approach is to iterate through the array and use the values as indices to mark the presence of elements. If we encounter a positive value at the index corresponding to the current element, it means that element is missing, and we add it to the result list.