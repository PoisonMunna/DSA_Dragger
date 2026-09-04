# 796. Rotate String

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is to check whether goal is a substring of s + s, while also making sure both strings have the same length.

class Solution(object):
    def rotateString(self, s, goal):
        if len(s) != len(goal): # length match
            return False

        return goal in (s + s) # Concate 2 time and check goal is present or not

# The core concept is that every possible rotation of s will appear as a substring inside s + s. For example, s = "abcde" → s + s = "abcdeabcde", which contains "cdeab" and "deabc" as substrings. Therefore, if goal has the same length as s and exists inside s + s, it must be a valid rotation.