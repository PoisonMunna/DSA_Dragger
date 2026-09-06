# 26. Remove Duplicates from Sorted Array

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution:
    def removeDuplicates(self, nums):
        i = 0   # pointer for pointer until correct

        for j in range(1, len(nums)): # pointer for array transversal
            if nums[j] != nums[i]: # if character mismatch
                i += 1  # place new elemnt in next place
                nums[i] = nums[j] # update

        return i + 1 # for numberical value +1 in i pointer

# The core concept is the two-pointer technique. Since the array is sorted, keep one pointer i for the position of the last unique element and another pointer j to scan the array. When nums[j] != nums[i], move i forward and put nums[j] at nums[i].