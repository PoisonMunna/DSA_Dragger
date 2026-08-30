# 819. Most Common Word

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is used a set for banned words, a hash map to count non-banned words.

import re # For regular expression 
class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        banned = set(banned) # Set for banned words

        # r'[a-zA-Z]+' it takes only small and capital alphabet as regular expression.
        words=re.findall(r'[a-zA-Z]+',paragraph.lower()) # Make array of words of sentence and lowercase every words.

        count={} # dictionary
        for word in words:
            if word not in banned: # for non-banned words
                count[word] = count.get(word, 0) + 1 # count words

        # max(count) give only the key that have max value when order in alphabetically (last in dictionary).
        return max(count, key=count.get) # key=count.get -> gives the key that have max count in its value.

# The core concept is hashing/frequency counting. We normalize the paragraph by converting it to lowercase and extracting only words, ignoring punctuation. A set is used to quickly identify banned words, while a hash map stores the frequency of each valid word. Finally, we find the word with the highest frequency.