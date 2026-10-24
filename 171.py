# 211. Design Add and Search Words Data Structure

# The optimal approach is Trie + DFS
# Complexity: Time: O(L), space: O(T) where L be the word length and K the number of children

class WordDictionary:

    def __init__(self):
        # Each dictionary represents a Trie node.
        self.root = {}

    def addWord(self, word):
        node = self.root

        # Insert each character into the Trie.
        for ch in word:
            if ch not in node:
                node[ch] = {}

            node = node[ch]

        # Mark the end of a complete word.
        node["#"] = True

    def search(self, word):

        def dfs(index, node):
            # The word matches if we reach its end marker.
            if index == len(word):
                return "#" in node

            ch = word[index]

            if ch == ".":
                # Wildcard: try every possible next character.
                for key, child in node.items():
                    if key != "#" and dfs(index + 1, child):
                        return True

                return False

            # No matching character means no valid word.
            if ch not in node:
                return False

            return dfs(index + 1, node[ch])

        return dfs(0, self.root)

# The core concept is a Trie (Prefix Tree) for storing words character by character. Use DFS or backtracking to search words, especially when the search pattern contains the wildcard.