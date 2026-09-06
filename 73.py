# 80. Remove Duplicates from Sorted Array II

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution:
    def removeDuplicates(self, nums):
        i = 0 

        for x in nums:
            if i < 2 or x != nums[i - 2]: # i<2 for startng condition and check previous second element
                nums[i] = x
                i += 1

        return i

# The core concept is the two-pointer technique. Since the array is sorted, keep one pointer i for the position of the last unique element and another pointer j to scan the array. When nums[j] != nums[i], move i forward and put nums[j] at nums[i].