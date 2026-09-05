# 392. Is Subsequence

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is to use the two-pointer approach.

class Solution:
    def isSubsequence(self, s, t):
        i = 0 # Count

        for j in range(len(t)):
            if i < len(s) and s[i] == t[j]: # if element match increase count
                i += 1

        return i == len(s) # check 

# The core concept is use one pointer i for string s and another pointer j for string t. We move j through t one character at a time. Whenever s[i] matches t[j], we move i forward because we successfully found the next required character of s. If they don't match, we simply skip that character in t and continue. At the end, if i has reached the length of s, it means every character of s was found in the correct order, so s is a subsequence of t.

