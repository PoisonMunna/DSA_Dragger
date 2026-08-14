# 49. Group Anagrams

# Time Complexity: O(n*k) , Space Complexity: O(n*k)
# The optimized approach is to use a hash map.
class Solution(object):
    def groupAnagrams(self, strs):
        group={}
        for word in strs:
            count=[0]*26 # This makes a list of 26 elements with all values as 0.
            for ch in word:
                count[ord(ch)-ord('a')]+=1
            key=tuple(count) # Convert the count list to a tuple to use as a dictionary key
            if key not in group: # The key in group are different for distinct anagrams.
                group[key]=[] 
            group[key].append(word) 
        return list(group.values()) #values() method returns a view object that displays a list of all the values in the dictionary.

# Core concept of this approach is to use a hash map to group anagrams together. We create a list of size 26 (for each letter of the alphabet) to count the occurrences of each character in each word. We then convert this count list to a tuple, which serves as a unique key for the anagram group. If the key does not exist in the hash map, we create a new entry with an empty list. We then append the current word to the corresponding list in the hash map. Finally, we return all the grouped anagrams as a list of lists.

# Hint: Imagine the Dictionary as key is sorted string and value is list of anagrams.
"""
 groups = {
    "aet": ["eat", "tea", "ate"],
    "ant": ["tan", "nat"],
    ...
}
"""
