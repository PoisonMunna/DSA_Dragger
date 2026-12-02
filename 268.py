# LeetCode 676 – Implement Magic Dictionary

# Optimal Approach: Trie (Prefix Tree) + DFS
# Complexity: Time: O(L) for buildDict, O(26 × L) for search, Space: O(N × L)

class MagicDictionary(object):

    def __init__(self):
        # Initialize the dictionary to store words
        self.words = set()

    def buildDict(self, dictionary):
        # Store all dictionary words in a Hash Set
        self.words = set(dictionary)

    def search(self, searchWord):
        # Traverse each character of the search word
        for i in range(len(searchWord)):

            # Try replacing the current character with another character
            for char in "abcdefghijklmnopqrstuvwxyz":

                # Skip the original character
                if char == searchWord[i]:
                    continue

                # Create a modified word
                newWord = searchWord[:i] + char + searchWord[i + 1:]

                # Check whether the modified word exists
                if newWord in self.words:
                    return True

        # Return False if no matching word is found
        return False


# The core concept is to use a Hash Set to store all dictionary words and efficiently check whether a search word can match any dictionary word by changing exactly one character. First, insert all dictionary words into a Hash Set for fast lookup. During searching, traverse each character of the search word and try replacing it with every other lowercase English letter except the original character. For each replacement, create a modified word and check whether it exists in the Hash Set. If a modified word is found, return True because exactly one character has been changed. If no replacement matches any dictionary word, return False.
