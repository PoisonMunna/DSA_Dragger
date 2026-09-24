# 540. Single Element in a Sorted Array

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution:
    def singleNonDuplicate(self, nums):
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            # element appear in pair so it first element in index 0,2,4... so to make sure not take odd place element 
            if mid % 2 == 1:
                mid -= 1

            if nums[mid] == nums[mid + 1]:
                left = mid + 2
            else:
                right = mid

        return nums[left]
    
# The core concept is every element except one appears twice, and the pairs follow a consistent index pattern before the unique element. Make mid even so it points to the beginning of a pair, then compare nums[mid] and nums[mid + 1]. If they match, the unique element is to the right; otherwise, it is at mid or to the left.