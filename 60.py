# 344. Reverse String

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution(object):
    def reverseString(self, s):
        left = 0 # left pointer initialize
        right = len(s) - 1 # right pointer iinitialize

        while left < right:
            s[left], s[right] = s[right], s[left]  # swap
            left += 1
            right -= 1

# The core concept is to use two pointers, where one starts from the beginning and the other starts from the end. Swap the elements at both pointers, then move them toward the center until they meet. This reverses the string in-place without using extra space.