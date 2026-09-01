# 88. Merge Sorted Array

# Time Complexity: O(m+ n), Space Complexity: O(1)
# The optimal approach is using the two-pointer.

class Solution:
    def merge(self, nums1, m, nums2, n):
        i = m - 1 # last index
        j = n - 1 # last index
        k = m + n - 1 # last index of nums1 extra space 

        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i] # if nums1 greater
                i -= 1
            else:
                nums1[k] = nums2[j] # if nums2 greater
                j -= 1

            k -= 1

        # If nums2 still has elements, in case nums1 ended
        while j >= 0: 
            nums1[k] = nums2[j]
            j -= 1
            k -= 1

# The core concept is use the two-pointer approach from the end because nums1 has extra space at the end. Compare the largest elements of nums1 and nums2, place the larger one at the last available position, and move the corresponding pointer backward. Continue until all elements of nums2 are placed.