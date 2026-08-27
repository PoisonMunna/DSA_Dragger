# 290. Word Pattern

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is to use two hash maps (character → word and word → character) while traversing the pattern and words together.

class Solution(object):
    def wordPattern(self, pattern, s):
        words = s.split() # split func. is used convert sentence into array of words

        if len(pattern) != len(words):
            return False

        char_to_word = {} # Initialized for character to word
        word_to_char = {} # Initialized for word to character 

        for c, word in zip(pattern, words): # zip() func. is used to combine elements from two or more sequences position by position.

            if c in char_to_word and char_to_word[c] != word: # check if each character to word not matched
                return False

            if word in word_to_char and word_to_char[word] != c: # check if each word to character not matched
                return False

            char_to_word[c] = word # Initialization
            word_to_char[word] = c # Initialization

        return True

# The core concept is the pattern and words must have a one-to-one mapping, meaning each pattern character should always map to the same word, and each word should map back to only one pattern character.