# 442. Find All Duplicates in an Array

# Time Complexity: O(n), Space Complexity: O(1)
# The optimized approach is to iterate through the array and use the values as indices to mark the presence of elements. If we encounter a negative value at the index corresponding to the current element, it means we have already seen that element, and we add it to the result list.

class Solution:
    def findDuplicates(self, nums):
        result = set() # Use a set to store the duplicates found in the array.

        for num in nums:
            index = abs(num) - 1 # Use the absolute value of the current number minus 1 as the index to mark the presence of the element in the array.

            if nums[index] < 0:
                result.add(abs(num)) # If the value at the index is negative, it means it already exists, so we add it to the result set.
            else:
                nums[index] = -nums[index] # If the value at the index is positive, we mark it as seen by negating the value at that index.

        return list(result)

# Core concept of this approach is to iterate through the array and use the values as indices to mark the presence of elements. If we encounter a negative value at the index corresponding to the current element, it means we have already seen that element, and we add it to the result list.