# 127 – Word Ladder

# Optimal Approach: Breadth First Search (BFS) + HashSet
# Complexity: Time: O(N × L²), Space: O(N × L)
# Where N = Number of words and L = Length of each word

class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):

        # Convert the word list into a set for fast lookup
        wordSet = set(wordList)

        # Check whether the end word exists in the word list
        if endWord not in wordSet:
            return 0

        # Initialize the BFS queue with the starting word and level
        queue = [(beginWord, 1)]

        # Mark the starting word as visited
        visited = set([beginWord])

        # Traverse the queue using BFS
        while queue:

            # Remove the first word and its transformation level
            word, level = queue.pop(0)

            # Check each character position in the current word
            for i in range(len(word)):

                # Store the original character
                original = word[i]

                # Try replacing the character with every lowercase letter
                for char in 'abcdefghijklmnopqrstuvwxyz':

                    # Skip the original character
                    if char == original:
                        continue

                    # Create a new word by replacing one character
                    newWord = word[:i] + char + word[i + 1:]

                    # Check whether the new word is in the word list
                    if newWord in wordSet and newWord not in visited:

                        # Check whether the destination word is reached
                        if newWord == endWord:
                            return level + 1

                        # Mark the new word as visited
                        visited.add(newWord)

                        # Add the new word to the BFS queue
                        queue.append((newWord, level + 1))

        # Return 0 if no transformation sequence exists
        return 0

# The core concept is to find the shortest transformation sequence from beginWord to endWord, changing only one character at a time. First, convert the word list into a set for fast lookup. Then use BFS to explore all possible one-character transformations level by level. For each word, replace every character with letters from a to z and check whether the newly formed word exists in the word list. If the destination word is found, return the current level plus one. Use a visited set to avoid processing the same word multiple times. Since BFS explores transformations level by level, it guarantees the shortest transformation sequence. If no valid sequence exists, return 0.