# 67. Add Binary

# Time Complexity: O(n + m), Space Complexity: O(n + m)
# The optimal approach is to use two pointers from the end + one carry variable to add the binary digits without converting the entire strings into decimal numbers.

class Solution(object):
    def compareVersion(self, version1, version2):
        i = 0
        j = 0

        n = len(version1)
        m = len(version2)

        while i < n or j < m:

            # Get number from version1
            num1 = 0
            while i < n and version1[i] != '.':
                num1 = num1 * 10 + int(version1[i])
                i += 1

            # Get number from version2
            num2 = 0
            while j < m and version2[j] != '.':
                num2 = num2 * 10 + int(version2[j])
                j += 1

            # Compare current sections
            if num1 > num2:
                return 1
            elif num1 < num2:
                return -1

            # Skip '.'
            i += 1
            j += 1

        return 0 # if same

# The core concept is to add two binary strings from right to left, just like normal addition, while keeping track of a carry. For each position, add the two digits and the carry; the result digit is total % 2 and the new carry is total // 2.