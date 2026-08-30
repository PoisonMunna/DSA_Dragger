# 890. Find and Replace Pattern

# Time Complexity: O(N × L) , Space Complexity: O(1) ----- N = number of words , L = length of each word/pattern
# The optimal approach is use two-way character mapping (pattern ↔ word) to ensure a one-to-one/bijective relationship in O(N × L) time and O(1) extra space.

class Solution(object):
    def findAndReplacePattern(self, words, pattern):
        ans =[]
        for word in words:
            p_to_w = {} # pattern to word mapping
            w_to_p = {} # word to pattern mapping
            match = True

            for p,w in zip(pattern,word): #zipping
                if p in p_to_w and p_to_w[p]!=w: # check it not mapped to different word
                    match = False
                    break
                if w in w_to_p and w_to_p[w]!=p: # check it not mapped to different word
                    match = False
                    break
                p_to_w[p] = w # Mapping
                w_to_p[w] = p # Mapping
            if match:
                ans.append(word)
        return ans 

# The core concept is to check whether each word follows the same **one-to-one mapping** as the pattern. We maintain two mappings, **pattern → word** and **word → pattern**, to ensure that two different characters don’t map to the same character. If any mapping conflicts, the word is rejected; otherwise, it matches the pattern.
