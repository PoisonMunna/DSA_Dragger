# 28. Find the Index of the First Occurrence in a String

# Time Complexity: O(n + m), Space Complexity: O(m)
# The optimal approach is to use the KMP algorithm with an LPS array to skip unnecessary comparisons.
class Solution(object):
    def lengthOfLastWord(self, s):
        i=len(s)-1
        count=0

        # Check for if it last string is not space
        while i>=0 and s[i]==' ':
            i-=1

        # check for last word till sace
        while i>=0 and s[i]!=' ':
            count+=1
            i-=1
        
        return count

# The core concept is to find where needle first appears in haystack while avoiding repeated comparisons; KMP uses the LPS array to know how far to move the pattern after a mismatch instead of starting from the beginning.

