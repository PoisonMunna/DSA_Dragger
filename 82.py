# 76. Minimum Window Substring

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window + Frequency Count

class Solution:
    def minWindow(self, s, t):

        # Count how many times each character is required
        need = [0] * 128

        for ch in t:
            need[ord(ch)] += 1

        # Number of characters still needed
        required = len(t)

        left = 0
        start = 0
        min_len = float("inf")

        for right in range(len(s)):

            # Add s[right] to the window
            idx = ord(s[right])

            # If need[idx] > 0, this character is still needed
            if need[idx] > 0:
                required -= 1

            # Decrease because this character is now inside window
            need[idx] -= 1

            # Window is valid when required == 0
            while required == 0:

                # Check if current window is smaller
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                # Remove s[left] from the window
                left_idx = ord(s[left])
                need[left_idx] += 1

                # If need[left_idx] > 0,
                # we just removed a character that was required
                if need[left_idx] > 0:
                    required += 1

                # Move left pointer
                left += 1

        # No valid window found
        if min_len == float("inf"):
            return ""

        # Return the smallest window
        return s[start:start + min_len]

# The core concept is sliding window use two pointers, left and right, to maintain a window in s. Move right to expand the window until it contains all characters of t, then move left to shrink it while it remains valid. Keep track of the smallest valid window found.
