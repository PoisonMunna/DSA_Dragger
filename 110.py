# 33. Search in Rotated Sorted Array

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2 

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]: # if left to mid is sorted
                if nums[left] <= target < nums[mid]: 
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]: # if mid to right is sorted
                    left = mid + 1
                else:
                    right = mid - 1

        return -1

# The core concept is at every step, one half of the rotated array is guaranteed to be sorted. Check which half is sorted, then determine whether the target lies within its range. Search the relevant half and discard the other half.