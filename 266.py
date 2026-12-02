# LeetCode 720 – Longest Word in Dictionary

# Optimal Approach: Sorting + Hash Set
# Complexity: Time: O(N × L + N log N), Space: O(N × L)

class Solution(object):
    def longestWord(self, words):

        # Sort words lexicographically
        words.sort()

        # Initialize a set with an empty string
        valid = {""}

        # Initialize the longest valid word
        result = ""

        # Traverse all words
        for word in words:

            # Check whether the previous prefix exists
            if word[:-1] in valid:

                # Add the current word to the valid set
                valid.add(word)

                # Update the result if the word is longer
                if len(word) > len(result):
                    result = word

        # Return the longest valid word
        return result


# The core concept is to use sorting and a Hash Set to find the longest word whose every prefix is present in the dictionary. First, sort all words lexicographically so that smaller prefixes are processed before longer words. Initialize a Hash Set with an empty string, which acts as the starting prefix. Then traverse each word and check whether its prefix formed by removing the last character exists in the set. If the prefix exists, add the current word to the set because all its prefixes are valid. Update the result whenever a longer valid word is found. Since words are sorted lexicographically, the first word encountered among words of equal length is the lexicographically smallest. Finally, return the longest valid word.