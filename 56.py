# 283. Move Zeroes

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

class Solution(object):
    def moveZeroes(self, nums):
        pos = 0 # index for non-zero element

        for i in range(len(nums)):
            if nums[i]!=0: # if current pointer value is not 0
                nums[pos],nums[i]=nums[i],nums[pos] # swap
                pos+=1

# The core concept is to use two pointers, where one pointer scans the array and the other tracks the position for the next non-zero element. Whenever a non-zero element is found, place it at the `pos` pointer, automatically moving all zeroes toward the end while maintaining order.

        