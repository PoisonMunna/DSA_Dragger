# 153. Find Minimum in Rotated Sorted Array

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def findMin(self, nums):
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]

# The core concept is the array is sorted but rotated, so binary search is used to find the minimum efficiently. Compare nums[mid] with nums[right]: if nums[mid] is greater, the minimum lies to the right; otherwise, it lies at mid or to the left. Continue shrinking the search range until left == right.