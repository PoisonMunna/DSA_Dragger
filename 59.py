# 27. Remove Element

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution(object):
    def removeElement(self, nums, val):
        k = 0  # index for next valid element

        for i in range(len(nums)):
            if nums[i] != val:  # if current value is not val
                nums[k] = nums[i]
                k += 1

        return k

# The core concept is to use two pointers, where one pointer scans the array and the other tracks the position for the next element that should be kept. Whenever an element different from val is found, place it at the pos pointer and move pos forward. At the end, pos represents the number of elements remaining.