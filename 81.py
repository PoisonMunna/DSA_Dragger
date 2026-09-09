# 438. Find All Anagrams in a String

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is use a fixed-size sliding window + frequency array to find all matching anagrams.

class Solution:
    def findAnagrams(self, s, p):
        if len(p) > len(s):
            return []

        need = [0] * 26  # p's frequency table
        window = [0] * 26 # for current window
        result = []

        # Frequency of p
        for c in p:
            need[ord(c) - ord('a')] += 1

        # Sliding window
        for i, c in enumerate(s):
            window[ord(c) - ord('a')] += 1

            # Keep window size = len(p)
            if i >= len(p):
                left = s[i - len(p)]
                window[ord(left) - ord('a')] -= 1

            # Anagram found
            if window == need:
                result.append(i - len(p) + 1)

        return result

# The core concept is an anagram has the same character frequencies as the pattern. Maintain a window of size len(p) in s. Add the new character and remove the character leaving the window. If frequencies match, record the window's starting index.