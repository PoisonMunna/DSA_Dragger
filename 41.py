# 791. Custom Sort String

#Time Complexity = O(n + m), Space Complexity = O(1)
# The Optimal approach is to use a frequency array/hash map to count s, process characters according to order, then append remaining characters — O(n + m) time and O(1) extra space for the 26 lowercase letters.

class Solution:
    def customSortString(self, order, s):
        count = {} 

        for ch in s: # Hash mapping the 's' array elements.
            count[ch] = count.get(ch, 0) + 1

        result = []

        for ch in order:
            if ch in count:
                result.append(ch * count[ch]) # Adding the 's' element that appear in 'order' element to its total count 
                del count[ch] # delete element from count for prevent mismatchness.

        for ch in count:
            result.append(ch * count[ch]) # Adding the rest left element of 's' element that store in 'count' hashmap.

        return ''.join(result) # join the character of element 
    
# The core concept is frequency counting + custom ordering. Count how many times each character appears in s, then iterate through order and append each character according to its frequency. Finally, append any characters that were not present in order.