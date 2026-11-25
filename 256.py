# 17. Letter Combinations of a Phone Number

# Optimal Approach: Backtracking (BFS-style)
# Complexity: Time: O(n x (4 ^ n)), Space: O(n)

class Solution:
    def letterCombinations(self, digits):

        # If input is empty, return an empty list
        if not digits:
            return []

        # Phone keypad mapping (index represents the digit)
        phone = [
            "", "", "abc", "def", "ghi",
            "jkl", "mno", "pqrs", "tuv", "wxyz"
        ]

        # Stores all possible letter combinations
        result = []

        # Recursive function to generate combinations
        def backtrack(index, path):

            # Base condition:
            # If all digits are processed, save the combination
            if index == len(digits):
                result.append("".join(path))
                return

            # Get all letters corresponding to the current digit
            for char in phone[int(digits[index])]:

                # Choose: Add the current letter to the path
                path.append(char)

                # Explore: Move to the next digit
                backtrack(index + 1, path)

                # Backtrack: Remove the last letter
                # to try another possible letter
                path.pop()

        # Start recursion from index 0 with an empty path
        backtrack(0, [])

        # Return all generated combinations
        return result

# The core concept of this problem is Backtracking (Choose → Explore → Undo). We use a phone keypad mapping to get letters for each digit. Recursively choose one letter at a time and move to the next digit until a complete combination is formed. Store the combination in the result and use pop() to backtrack and explore other possible combinations.