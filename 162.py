# 162. Find Peak Element

# Time Complexity: O(log n), Space Complexity: O(1)
# The optimal approach is Binary Search.

class Solution(object):
    def findPeakElement(self, nums):
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[mid + 1]:
                right = mid
            else:
                left = mid + 1

        return left

# The core concept is Binary Search. Compare nums[mid] with nums[mid + 1]. If nums[mid] > nums[mid + 1], a peak exists at the middle or on its left, so update right = mid. Otherwise, move right by setting left = mid + 1. Continue until left == right; this index is a peak element. The time complexity is (O(log n)) and space complexity is (O(1)).