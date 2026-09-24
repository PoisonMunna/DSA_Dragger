# 4. Median of Two Sorted Arrays

# Time Complexity: O(log(min(m, n))), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        # Guarantee that nums1 is the smaller array.
        # This ensures the binary search runs on the shortest possible space.
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        left, right = 0, m
        
        # Total elements required in the left half of the imaginary merged array
        half_len = (m + n + 1) // 2

        while left <= right:
            partition1 = (left + right) // 2
            partition2 = half_len - partition1

            # Extract the 4 boundary values around the partition lines.
            # Use -infinity and +infinity for edge cases where the partition is at index 0 or the very end.
            maxLeft1 = float('-inf') if partition1 == 0 else nums1[partition1 - 1]
            minRight1 = float('inf') if partition1 == m else nums1[partition1]

            maxLeft2 = float('-inf') if partition2 == 0 else nums2[partition2 - 1]
            minRight2 = float('inf') if partition2 == n else nums2[partition2]

            # Cross-check to confirm if the perfect median partition is found
            if maxLeft1 <= minRight2 and maxLeft2 <= minRight1:
                
                # Odd total length: the median is simply the largest value on the left side
                if (m + n) % 2 == 1:
                    return float(max(maxLeft1, maxLeft2))
                
                # Even total length: the median is the average of the two middlemost values
                return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2.0
            
            # maxLeft1 is too large; we must move the partition in nums1 to the left
            elif maxLeft1 > minRight2:
                right = partition1 - 1
                
            # maxLeft2 is too large; we must move the partition in nums1 to the right
            else:
                left = partition1 + 1

# The core concept is to partition two sorted arrays so that the left side contains half of the combined elements and every left element is less than or equal to every right element. Binary search the smaller array to find a valid partition. The median is calculated from the boundary elements without merging the arrays.