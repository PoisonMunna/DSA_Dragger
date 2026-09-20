# 35. Search Insert Position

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

        return left  # if not found left pointer be its indexed position

# The core concept is Binary Search on a sorted array to find the target's index. If the target exists, return its index; otherwise, return the position where it should be inserted to maintain sorted order. Compare the target with the middle element and adjust the search range accordingly.