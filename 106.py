# 704. Binary Search

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def search(self, nums, target):
        left = 0  # left pointer
        right = len(nums) - 1  # right pointer

        while left <= right:
            mid = (left + right) // 2 # mid pointer

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return -1

# The core concept is Binary Search finds a target in a sorted array by repeatedly dividing the search range into two halves. It checks the middle element and eliminates the half where the target cannot exist. If the target is smaller, search the left half; if larger, search the right half.
         