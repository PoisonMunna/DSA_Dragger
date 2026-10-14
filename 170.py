# 208. Implement Trie (Prefix Tree)

# The optimal approach is Trie (Prefix Tree)
#  Action :            insert    search    startsWith 
# Time Complexity:     O(n)      O(n)       O(n)
# Space Complexity:    O(n)      O(1)       O(1)

class Trie(object):

    def __init__(self):
        # Store child characters for each node
        self.children = {}

        # Store complete words separately
        self.is_end = set()

    def insert(self, word):
        # Start from the root
        curr = self.children

        # Traverse each character in the word
        for ch in word:
            # Create a new node if the character doesn't exist
            if ch not in curr:
                curr[ch] = {}
            # Move to the next character's node
            curr = curr[ch]

        # Mark the complete word as inserted
        self.is_end.add(word)

    def search(self, word):
        # Start from the root
        curr = self.children

        # Traverse each character in the word
        for ch in word:
            # If any character is missing, the word doesn't exist
            if ch not in curr:
                return False
            # Move to the next node
            curr = curr[ch]

        # Return True only if the complete word was inserted
        return word in self.is_end

    def startsWith(self, prefix):
        # Start from the root
        curr = self.children

        # Traverse each character in the prefix
        for ch in prefix:
            # If any character is missing, the prefix doesn't exist
            if ch not in curr:
                return False
            # Move to the next node
            curr = curr[ch]

        # All prefix characters exist
        return True

# The core concept is each Trie node stores a dictionary of child characters and an is_end flag. Insert characters one by one, creating nodes when necessary. Search follows the character path and checks is_end to confirm a complete word. startsWith only checks whether the prefix path exists.