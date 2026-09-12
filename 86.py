# 1456. Maximum Number of Vowels in a Substring of Given Length

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimal approach is Sliding Window 

class Solution(object):

    def maxVowels(self, s, k):
        vowels = "aeiou"
        
        count = 0

        # First window
        for i in range(k):
            if s[i] in vowels:
                count += 1

        ans = count

        # Sliding window
        for i in range(k, len(s)):
            
            # Add new character
            if s[i] in vowels:
                count += 1

            # Remove old character
            if s[i-k] in vowels:
                count -= 1

            ans = max(ans, count)

        return ans

# The core concept is Fixed-Size Sliding Window. We maintain a window of exactly k characters. First, count the vowels in the first window. Then slide the window one character at a time: add the new character entering the window and remove the old character leaving the window. Keep updating the maximum vowel count.