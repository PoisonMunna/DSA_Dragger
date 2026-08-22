# 387. First Unique Character in a String

# Time Complexity: O(n), Space Complexity: O(n)
# The optimized approach is to use a hash map to count the occurrences of each character in the string and then iterate through the string again to find the first character with a count of 1.

class Solution(object):
    def firstUniqChar(self, s):
        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1 # Count the occurrences of each character in the string and store it in the hash map.

        for i, ch in enumerate(s):
            if count[ch] == 1: # Check if the character has a count of 1 in the hash map, indicating that it is unique.
                return i

        return -1

# Core concept of this approach is to use a hash map to count the occurrences of each character in the string. The idea is to iterate through the string and count the occurrences of each character and store it in a hash map. Then, we iterate through the string again and check if each character has a count of 1 in the hash map, indicating that it is unique. If we find a character with a count of 1, we return its index. If no unique character is found, we return -1.