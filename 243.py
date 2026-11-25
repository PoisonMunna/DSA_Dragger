# 126 – Word Ladder II

# Optimal Approach: Breadth First Search (BFS) + Depth First Search (DFS) + Backtracking
# Complexity: Time: O(N × L × 26 + P × L), Space: O(N × L + P × L)
# Where N = Number of words, L = Length of each word, P = Number of shortest transformation sequences

from collections import deque, defaultdict

class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):

        # Convert the word list into a set for fast lookup
        wordSet = set(wordList)

        # Check whether the end word exists in the word list
        if endWord not in wordSet:
            return []

        # Initialize the BFS queue with the starting word
        queue = deque([beginWord])

        # Store the shortest distance of each word from the starting word
        distance = {beginWord: 0}

        # Store all previous words that can reach the current word
        parents = defaultdict(list)

        # Get the length of each word
        L = len(beginWord)

        # Perform BFS to find all shortest transformation paths
        while queue:

            # Remove the first word from the queue
            word = queue.popleft()

            # Get the current distance of the word
            level = distance[word]

            # Stop exploring words at or beyond the destination level
            if endWord in distance and level >= distance[endWord]:
                continue

            # Check each character position in the current word
            for i in range(L):

                # Store the original character
                original = word[i]

                # Try replacing the character with every lowercase letter
                for char in 'abcdefghijklmnopqrstuvwxyz':

                    # Skip the original character
                    if char == original:
                        continue

                    # Create a new word by replacing one character
                    newWord = word[:i] + char + word[i + 1:]

                    # Check whether the new word exists in the word list
                    if newWord in wordSet:

                        # Check whether the word has been visited
                        if newWord not in distance:

                            # Store the shortest distance of the new word
                            distance[newWord] = level + 1

                            # Add the new word to the BFS queue
                            queue.append(newWord)

                        # Check whether this word belongs to the shortest path
                        if distance[newWord] == level + 1:

                            # Store the current word as a parent
                            parents[newWord].append(word)

        # Store all shortest transformation sequences
        result = []

        # Store the current transformation path
        path = [endWord]

        # DFS function to generate all shortest paths
        def dfs(word):

            # Check whether the starting word is reached
            if word == beginWord:

                # Reverse the path to get the correct transformation order
                result.append(path[::-1])

                # Stop further recursion
                return

            # Traverse all parent words of the current word
            for prevWord in parents[word]:

                # Add the previous word to the current path
                path.append(prevWord)

                # Recursively explore the previous word
                dfs(prevWord)

                # Backtrack by removing the previous word
                path.pop()

        # Generate all shortest transformation sequences
        if endWord in distance:
            dfs(endWord)

        # Return all shortest transformation sequences
        return result

# The core concept is to find all shortest transformation sequences from beginWord to endWord. First, use BFS to explore possible one-character transformations level by level. Maintain a distance dictionary to track the shortest distance of each word and a parents dictionary to store all previous words that reach the current word through the shortest path. If multiple words reach the same word at the same shortest distance, store all of them. After BFS completes, use DFS with backtracking to reconstruct every shortest transformation sequence from endWord to beginWord. Finally, reverse each path and return all shortest sequences. BFS guarantees the shortest distance, while DFS generates all possible shortest paths.