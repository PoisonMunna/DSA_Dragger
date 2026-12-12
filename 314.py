# 9: Palindrome Number

# Optimal Approach: Reverse Half of the Number
# Complexity: Time: (O(log n)), Space: (O(1))

class Solution:
    def isPalindrome(self, x):

        # Negative numbers are not palindromes
        if x < 0:
            return False

        # Numbers ending in 0 cannot be palindromes
        if x != 0 and x % 10 == 0:
            return False

        reversed_half = 0

        while x > reversed_half:

            digit = x % 10

            reversed_half = reversed_half * 10 + digit

            x //= 10

        # Handle even and odd digit numbers
        return x == reversed_half or x == reversed_half // 10

# Core Concept: Reverse only half of the number instead of reversing the entire number. For even digits, both halves must match. For odd digits, remove the middle digit from the reversed half before comparing.