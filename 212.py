# 1400. Construct K Palindrome Strings

# Optimal Approach: Greedy + Character Frequency (Hash Map)
# Complexity: Time: O(n), Space: O(1)

class Solution:
    def canConstruct(self, s, k):
        # Cannot construct more non-empty palindromes than characters
        if len(s) < k:
            return False

        # Count frequency of every character
        freq = Counter(s)

        # Count characters with odd frequencies
        odd_count = sum(1 for count in freq.values() if count % 2 != 0)

        # Each odd-frequency character needs a palindrome center
        return odd_count <= k

# Count the frequency of every character and calculate how many characters have odd frequencies. Each palindrome can contain at most one odd-frequency character in its centre. Therefore, constructing exactly k non-empty palindromes is possible if the string length is at least k and the number of odd frequencies is at most k.