# 151. Reverse Words in a String

# Time Complexity: O(n), Space Complexity: O(n)
# The optimal approach is split the string into words, traverse them in reverse order, and join them with a single space.

class Solution(object):
    def reverseWords(self, s):
        return " ".join(s.split()[::-1]) # split 's' sentence and join each word in reverse with space

# ---------------------------------------------------------------------------------------------------------------------------------------------

class Solution(object):
    def reverseWords(self, s):
        words = s.split() # split word in sentence
        ans = [] # array to store in reverse

        for i in range(len(words) - 1, -1, -1): # start, stop, step (reverse)
            ans.append(words[i]) # add in array words one by one

        return " ".join(ans) # join them with space 

# The core concept is to first use split() to separate the string into individual words while automatically handling extra spaces. Then traverse the words from right to left, store them in the result, and finally use " ".join() to create the reversed sentence with exactly one space between words.