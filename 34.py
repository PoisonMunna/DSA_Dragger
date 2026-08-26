# 28. Find the Index of the First Occurrence in a String

# Time Complexity:  O(n + m), Space Complexity: O(m)
# The optimal approach is using KMP (Knuth-Morris-Pratt) algorithm with LPS (Longest Prefix Suffix) array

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



#------------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def strStr(self, haystack, needle):
        return haystack.find(needle) # For python only .find() gives you the index of the first occurrence.