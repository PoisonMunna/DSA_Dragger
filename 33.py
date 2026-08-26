# 14. Longest Common Prefix

# Time Complexity: O(n × m) where n = number of strings, m = length of the shortest string and Space Complexity: O(n)
# The optimal approach is match the string with its common prefixes.

class Solution(object):
    def longestCommonPrefix(self, strs):
        prefix=strs[0] # Initialize the first string

        for s in strs[1:]: # Match the string from index 0 to last element.
            while not s.startswith(prefix): # startswith() func. used to find where the element start with given string or not.
                prefix=prefix[:-1] # If not start then remove last element from the prefix
                if not prefix:
                    return "" # In case on no matching string so stop loop no further checking.
        
        return prefix

# The core concept is to find the characters that are common at the beginning of every string. We start by assuming the first string is the common prefix. Then, for each remaining string, we use startswith() to check whether it begins with the current prefix. If it does not, we continuously remove the last character from the prefix using prefix[:-1] until the string starts with it. We repeat this for all strings, and whatever remains in prefix at the end is the longest common prefix. The important idea is keep reducing the prefix until it matches every string.