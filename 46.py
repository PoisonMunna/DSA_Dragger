# 647. Palindromic Substrings

# The optimal approach is Manacher's Algorithm and Expand Around Center

# Manacher's Algorithm 
# Time Complexity: O(n), Space Complexity: O(n)

class Solution:
    def countSubstrings(self, s):
        # Transform string
        t = '^#' + '#'.join(s) + '#$' # convert abcda --> ^#a#b#c#d#a#$ , there gap beacme # and boundary are ^ and $

        n = len(t)
        p = [0] * n

        center = 0
        right = 0

        for i in range(1, n - 1):

            # Find mirror position
            mirror = 2 * center - i

            # Reuse previously calculated information
            if i < right:
                p[i] = min(right - i, p[mirror])

            # Try to expand
            while t[i + (1 + p[i])] == t[i - (1 + p[i])]:
                p[i] += 1

            # If palindrome goes beyond right,
            # update center and right
            if i + p[i] > right:
                center = i
                right = i + p[i]

        # Convert radius information to count
        return sum((x + 1) // 2 for x in p)

# The core concept is that every palindrome has a center, which can be either one character (odd length) or between two characters (even length). For every possible center, we expand left and right outward as long as s[left] == s[right]. Every successful expansion represents one palindromic substring, so we increment the count.

# Manacher's Algorithm : It is an algorithm used to find all palindromic substrings in O(n) time. Its main trick is to use the symmetry of palindromes: when we already know a large palindrome, we can use the information from the mirror position instead of checking characters from scratch. It first transforms the string so that odd and even-length palindromes are handled in the same way, then maintains the center and right boundary of the rightmost palindrome.

# -------------------------------------------------------------------------------------------------------------------------------------------

# Expand Around Center
# Time Complexity: O(n²), Space Complexity: O(1)

class Solution:
    def countSubstrings(self, s):
        count = 0

        for i in range(len(s)):

            # Odd length palindrome
            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]: # Check boundary
                count += 1
                left -= 1
                right += 1

            # Even length palindrome
            left = i
            right = i + 1

            while left >= 0 and right < len(s) and s[left] == s[right]: # Check boundary
                count += 1
                left -= 1
                right += 1

        return count

# The core concept is to reuse palindrome information from previously processed positions instead of expanding from scratch for every center. We transform the string so that odd and even-length palindromes can be handled uniformly, then use a palindrome's mirror position to initialize the current palindrome radius.