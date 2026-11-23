# 2351. First Letter to Appear Twice 

# The optimal approach is sort and seen
# Complexity: Time: O(n), space: O(1)

class Solution:
    def repeatedCharacter(self, s):
        seen = set()
        for c in s:
            if c in seen: # if already present
                return c
            seen.add(c)

# The core concept is use a set to store characters already visited. When a character appears again, return it immediately.
