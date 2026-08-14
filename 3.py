# 242. Valid Anagram

# Time Complexity: O(n) , Space Complexity: O(1)
# The optimized approach is to use a hash map.
class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False
        
        count= [0]*26 # This makes a list of 26 elements with all values as 0.
        for i in range(len(s)):
            count[ord(s[i])-ord('a')]+=1
            count[ord(t[i])-ord('a')]-=1

        return all (x == 0 for x in count) # Here all() function checks that all values in the list are 0 or not.

# Core concept of this approach is to use a hash map to count the occurrences of each character in both strings. We create a list of size 26 (for each letter of the alphabet) and increment the count for each character in the first string while decrementing the count for each character in the second string. If the two strings are anagrams, all counts should be zero at the end. We use the all() function to check if all values in the count list are zero, indicating that the two strings are anagrams.   
        