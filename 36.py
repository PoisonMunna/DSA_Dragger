# 58. Length of Last Word

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use one pointer moving backward and a counter to find the length of the last word without splitting or creating extra strings.

class Solution(object):
    def addBinary(self, a, b):
        i = len(a) - 1
        j = len(b) - 1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry: # Until no i,j,carry left
            digitA = int(a[i]) if i >= 0 else 0 # takes as value in integer and if not found let it be 0
            digitB = int(b[j]) if j >= 0 else 0 # takes as value in integer and if not found let it be 0

            total = digitA + digitB + carry # Count the total sum

            result.append(str(total % 2)) # Binary addition 
            carry = total // 2 # Save carry 

            i -= 1
            j -= 1

        return ''.join(result[::-1]) # return result in reverse beecause it store in reverse

# The core concept is start from the end of the string, skip any trailing spaces, and then count characters until you reach another space or the beginning of the string.