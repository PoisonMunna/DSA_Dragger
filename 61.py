# 75. Sort Colors

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the Dutch National Flag algorithm with three pointers.

class Solution(object):
    def sortColors(self, nums):
        low = 0 # low pointer
        mid = 0 # mid pointer
        high = len(nums) - 1 # high pointer

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]  # move 0 to left
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1  # 1 is already in correct middle section

            else:
                nums[mid], nums[high] = nums[high], nums[mid]  # move 2 to right
                high -= 1

# The core concept is to divide the array into three sections: 0s on the left, 1s in the middle, and 2s on the right. The mid pointer scans the array, low tracks where the next 0 should go, and high tracks where the next 2 should go. When a 2 is found, only high moves because the swapped element at mid still needs to be checked.

# The Dutch National Flag algorithm is a three-pointer technique used to divide an array containing three different values into three groups.
# Simple way to remember: 0 → send left, 1 → leave in middle, 2 → send right