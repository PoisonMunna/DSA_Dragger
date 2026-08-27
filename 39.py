# 205. Isomorphic Strings

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is to use two hash maps to track s → t and t → s mappings while traversing both strings together.

class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s) != len(t):
            return False

        s_to_t = {} # Initialized for s to t
        t_to_s = {} # Initialized for t to s

        for a, b in zip(s, t): # zip() func. is used to combine elements from two or more sequences position by position.

            if a in s_to_t and s_to_t[a] != b: # check if each s to t not matched
                return False

            if b in t_to_s and t_to_s[b] != a: # check if each t to s not matched
                return False

            s_to_t[a] = b # Initialization
            t_to_s[b] = a # Initialization

        return True

# The core concept is two strings are isomorphic if every character in the first string maps to exactly one character in the second string, and vice versa; therefore, we need to maintain a one-to-one mapping in both directions and verify that no character changes its mapping or two different characters map to the same character.      