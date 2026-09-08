# 424. Longest Repeating Character Replacement

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is using HashMap of current + sliding window

class Solution:
    def characterReplacement(self, s, k):
        count = [0] * 26  # Alphabet array
        left = max_freq = ans = 0 # left_pointer, max_freq of a charater in a sliding window , ans is length of slidig array

        for right in range(len(s)):
            i = ord(s[right]) - ord('A') # ord convert anything into UNISEC code value like A=65
            count[i] += 1  # index increment
            max_freq = max(max_freq, count[i]) # max among current and hashmap

            while right - left + 1 - max_freq > k: # until length-max_freq of same character
                count[ord(s[left]) - ord('A')] -= 1 # decrease count
                left += 1  # shift left pointer

            ans = max(ans, right - left + 1) # max of current length and earlier length store in ans

        return ans

# The core concept is expand right and count the character. Keep max_freq = highest frequency of any character in the current window. If window_size - max_freq > k, shrink from left. Track the maximum valid window length.