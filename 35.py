# 58. Length of Last Word

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use one pointer moving backward and a counter to find the length of the last word without splitting or creating extra strings.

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

# The core concept is start from the end of the string, skip any trailing spaces, and then count characters until you reach another space or the beginning of the string.

