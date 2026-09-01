# 125. Valid Palindrome

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

class Solution:
    def isPalindrome(self, s):
        left = 0 # starting pointer
        right = len(s) - 1 # ending pointer

        while left < right: # looping condition

            while left < right and not s[left].isalnum(): # for left space
                left += 1

            while left < right and not s[right].isalnum(): # for right space
                right -= 1

            if s[left].lower() != s[right].lower(): # if character not match
                return False

            # pointer moving if character match
            left += 1 
            right -= 1

        return True

# The core concept is to use the two-pointer approach. Put one pointer at the beginning and another at the end, skip non-alphanumeric characters, and compare the characters after converting them to the same case. If any pair is different, return False; if the pointers meet without a mismatch, return True.