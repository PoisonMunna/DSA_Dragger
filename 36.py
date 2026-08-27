# 67. Add Binary

# Time Complexity: O(n + m), Space Complexity: O(n + m)
# The optimal approach is to use two pointers from the end + one carry variable to add the binary digits without converting the entire strings into decimal numbers.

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

# The core concept is to add two binary strings from right to left, just like normal addition, while keeping track of a carry. For each position, add the two digits and the carry; the result digit is total % 2 and the new carry is total // 2.