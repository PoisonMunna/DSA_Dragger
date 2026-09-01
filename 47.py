# 459. Repeated Substring Pattern

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is String Trick that s includes in (s+s)[1:-1]

class Solution(object):
    def repeatedSubstringPattern(self, s):
        return s in (s+s)[1:-1]

# The core concept is that if s in repeating then it includes in (s+s)[1:-1] (double of its string of removal of 1st and last elements)