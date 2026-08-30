# 1662. Check If Two String Arrays are Equivalent

# Time Complexity: O(n + m), Space Complexity: O(n + m)
# The optimal approach is to use two pointers to compare characters directly across both string arrays.

class Solution(object):
    def arrayStringsAreEqual(self, word1, word2):
        return "".join(word1) == "".join(word2)

# The core concept is to use two pointers and compare characters one by one across both arrays. When one string ends, move to the next string, and return False on any mismatch; otherwise return True when both arrays finish together.