# 680. Valid Palindrome II

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution:
    def validPalindrome(self, s):
        def is_palindrome(left, right): # check palindrome condition
            while left < right:
                if s[left] != s[right]: # not equal
                    return False
                left += 1 # run both pointer
                right -= 1
            return True

        left, right = 0, len(s) - 1 # pointer initialize

        while left < right: 
            if s[left] != s[right]: 

                # for one element delete 
                return (
                    is_palindrome(left + 1, right) or is_palindrome(left, right - 1) # check palindrome removing that element
                )

            # normal pointer shift
            left += 1 
            right -= 1

        return True

# The core concept is using two pointers by compare characters from both ends and move inward when they match. At the first mismatch, use the one allowed deletion by skipping either the left or right character, then check if the remaining string is a palindrome.