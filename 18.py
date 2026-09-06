# 349. Intersection of Two Arrays
# Time Complexity: O(n + m) , Space Complexity: O(n + m)
# The optimized approach is to use set data structure to find the intersection of two arrays.

class Solution(object):
    def intersection(self, nums1, nums2):
        s1 = set(nums1)
        s2 = set(nums2)
        return list(s1&s2) # Intersection of two sets.

# Core concept of this approach is to use set data structure to find the intersection of two arrays. The idea is to convert both arrays into sets and then use the intersection operator (&) to find the common elements between the two sets. The result will be a set containing the common elements, which can be converted back to a list. This approach has a time complexity of O(n + m) and a space complexity of O(n + m).

#----------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def intersection(self, nums1, nums2):
        return list (set(nums1) & set(nums2))