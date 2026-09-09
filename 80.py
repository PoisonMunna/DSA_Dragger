# 567. Permutation in String

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is use a fixed-size sliding window with a 26-character frequency array.

class Solution:
    def checkInclusion(self, s1, s2):

        # s1 cannot fit inside s2
        if len(s1) > len(s2):
            return False

        # Frequency of characters required from s1
        need = [0] * 26

        # Frequency of characters in current window
        window = [0] * 26

        # Build frequency array for s1
        for c in s1:
            need[ord(c) - ord('a')] += 1

        # Slide through s2
        for i, c in enumerate(s2):

            # Add current character to window
            window[ord(c) - ord('a')] += 1

            # If window becomes too large,
            # remove the character on the left
            if i >= len(s1):
                left = s2[i - len(s1)]
                window[ord(left) - ord('a')] -= 1

            # If frequencies are identical,
            # current window is a permutation of s1
            if window == need:
                return True

        return False

# The core concept is permutation has the same character frequencies as the original string. Check every substring of s2 having length len(s1). Instead of rebuilding counts, add the new character and remove the old character as the window moves. If the frequencies match, return true.