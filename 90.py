# 1876. Substrings of Size Three with Distinct Characters

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window 

class Solution(object):
    def countGoodSubstrings(self, s):
        count = 0

        for i in range(len(s) - 2):
            if s[i] != s[i + 1] and s[i + 1] != s[i + 2] and s[i] != s[i + 2]:
                count += 1

        return count

# The core concept is Fixed-Size Sliding Window. The window size is always 3. Move the window one character at a time. Check whether the 3 characters are all distinct. If yes, increase the count.