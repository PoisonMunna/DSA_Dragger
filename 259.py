
# 131. Palindrome Partitioning

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(n x 2^n), Space: O(n)
# n = Length of the input string

class Solution:
    def partition(self, s):

        # Stores all valid palindrome partitions
        result = []

        # Recursive function to generate partitions
        def backtrack(start, path):

            # Base condition:
            # If entire string is processed, save the partition
            if start == len(s):
                result.append(path[:])
                return

            # Try every possible ending position
            for end in range(start, len(s)):

                # Get the current substring
                substring = s[start:end + 1]

                # Check whether substring is a palindrome
                if substring == substring[::-1]:

                    # Choose: Add palindrome to current path
                    path.append(substring)

                    # Explore: Process the remaining string
                    backtrack(end + 1, path)

                    # Backtrack: Remove the last substring
                    path.pop()

        # Start recursion from index 0
        backtrack(0, [])

        # Return all valid palindrome partitions
        return result


# Core Concept: The core concept of this problem is Backtracking (Choose -> Explore -> Undo). We try every possible substring starting from the current index. If the substring is a palindrome, we add it to the current path and recursively process the remaining string. When the entire string is processed, we store the partition. Using pop(), we remove the last substring and explore other possible palindrome partitions.
