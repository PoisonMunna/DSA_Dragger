# 28. Find the Index of the First Occurrence in a String

# Time Complexity:  O(n + m), Space Complexity: O(m)
# The optimal approach is using KMP (Knuth-Morris-Pratt) algorithm with LPS (Longest Proper Prefix which is also a Suffix) array

class Solution(object):
    def strStr(self, haystack, needle):
        if needle == "": # Empty Needle
            return 0

        # Build LPS array
        lps = [0] * len(needle) 

        j = 0 # Length of the previous matching prefix
        i = 1 # Position we're currently calculating

        while i < len(needle):
            if needle[i] == needle[j]: 
                j += 1
                lps[i] = j # store the current matching prefix length
                i += 1
            elif j > 0:
                j = lps[j - 1] # check whether the next suffix in same prefix is matched or not. For Example: 'ababa' have 'aba' to check also.
            else:
                lps[i] = 0 # No match and j=0 so direct implement value in lps array is 0
                i += 1

        # Search needle in haystack
        i = 0 # Position we're currently calculating
        j = 0 # Length of the previous matching prefix

        while i < len(haystack):
            if haystack[i] == needle[j]:
                i += 1
                j += 1

                if j == len(needle):
                    return i - j # if fully matched then index difference is starting index number

            elif j > 0:
                j = lps[j - 1] # check whether the next suffix in same prefix is matched or not. For Example: 'ababa' have 'aba' to check also.
            else:
                i += 1 # if j=0 and no match then only i increment

        return -1

# The core concept is uses the KMP (Knuth-Morris-Pratt) algorithm, which first builds an LPS array for the needle to understand which parts of the pattern can be reused after a mismatch. During the search, when characters match, both pointers move forward; when a mismatch occurs, instead of starting the comparison again from the beginning, KMP uses j = lps[j - 1] to jump to the next possible matching position. This avoids unnecessary repeated comparisons.

#----------------------------------
# LPS (Longest Proper Prefix which is also a Suffix) stores, for each position, the length of the longest prefix that is also a suffix of the substring up to that position.
# It helps KMP avoid starting from the beginning after a mismatch by reusing previously matched characters.

# Match: needle[i] == needle[j] → increase j, store lps[i] = j, and move i forward.
# Mismatch + j > 0: Characters don't match, but previous characters matched → set j = lps[j - 1] to find a smaller prefix; don't move i.
# Mismatch + j == 0: Characters don't match and there is nothing to reuse → set lps[i] = 0 and move i forward.

#----------------------------------
# KMP (Knuth-Morris-Pratt) finds the first occurrence of a pattern in a string without repeatedly comparing the same characters. It uses the LPS array to know where to continue in the pattern when a mismatch occurs, giving O(n + m) time.

# Match: haystack[i] == needle[j] → increase both i and j; if j == len(needle), the complete pattern is found.
# Mismatch + j > 0: Characters don't match, but some pattern characters already matched → set j = lps[j - 1] and keep i at the same position.
# Mismatch + j == 0: Characters don't match and nothing is matched yet → move i forward because there is no prefix to reuse.

#------------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def strStr(self, haystack, needle):
        return haystack.find(needle) # For python only .find() gives you the index of the first occurrence.