# 81. Search in Rotated Sorted Array II

# Time Complexity: O(n) worst case, Space Complexity: O(1)
# The optimal approach is Binary Search


class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return True

            if nums[left] == nums[mid] == nums[right]:  # skip condition may pointer not stuck
                left += 1
                right -= 1
                continue

            if nums[left] <= nums[mid]:   # if left to mid is sorted
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:  # if mid to right is sorted
                    left = mid + 1
                else:
                    right = mid - 1

        return False

# The core concept is problem is similar to LeetCode 33, but duplicates can make it difficult to identify the sorted half. When nums[left] == nums[mid] == nums[right], shrink both boundaries to remove ambiguity. In the worst case, this can lead to O(n) time.