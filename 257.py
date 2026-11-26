
# 22. Generate Parentheses

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(C x n), Space: O(n)
# C = Catalan number (number of valid combinations)

class Solution:
    def generateParenthesis(self, n):

        # Stores all valid combinations
        result = []

        # Recursive function to generate parentheses
        def backtrack(current, open_count, close_count):

            # Base condition:
            # If string length reaches 2*n, save the combination
            if len(current) == 2 * n:
                result.append(current)
                return

            # Option 1: Add opening bracket '('
            # Only if opening brackets used are less than n
            if open_count < n:

                # Choose + Explore
                backtrack(
                    current + "(",
                    open_count + 1,
                    close_count
                )

            # Option 2: Add closing bracket ')'
            # Only if closing brackets are less than opening brackets
            if close_count < open_count:

                # Choose + Explore
                backtrack(
                    current + ")",
                    open_count,
                    close_count + 1
                )

        # Start recursion with empty string and zero counts
        backtrack("", 0, 0)

        # Return all valid combinations
        return result


# Core Concept: The core concept of this problem is Backtracking (Choose -> Explore). We use two counters: open_count and close_count. Add '(' when open_count < n. Add ')' when close_count < open_count. These conditions prevent invalid parentheses combinations. Once the string length reaches 2*n, store it in result. Each recursive call explores a different valid combination.
