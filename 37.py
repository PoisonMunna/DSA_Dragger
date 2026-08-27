# 165. Compare Version Numbers

# Time Complexity: O(n + m), Space Complexity: O(1)
# The optimal approach is to use two pointers to extract and compare each version section one by one without converting the entire strings into arrays.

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

# The core concept is to compare the version numbers section by section, where each section is the number between two dots (.); leading zeros don't matter, and missing sections are treated as 0.