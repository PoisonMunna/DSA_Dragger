
# 79. Word Search

# Optimal Approach: Backtracking (DFS)
# Complexity: Time: O(m x n x 4^L), Space: O(L)
# m = Number of rows, n = Number of columns
# L = Length of the given word

class Solution:
    def exist(self, board, word):

        # Get the number of rows and columns
        rows = len(board)
        cols = len(board[0])

        # Recursive function to search the word
        def backtrack(r, c, index):

            # Base condition:
            # If all characters are matched, return True
            if index == len(word):
                return True

            # Check boundaries and character matching
            if (r < 0 or r >= rows or
                c < 0 or c >= cols or
                board[r][c] != word[index]):
                return False

            # Store the current character
            temp = board[r][c]

            # Mark the current cell as visited
            board[r][c] = "#"

            # Explore all four directions
            found = (
                backtrack(r + 1, c, index + 1) or  # Down
                backtrack(r - 1, c, index + 1) or  # Up
                backtrack(r, c + 1, index + 1) or  # Right
                backtrack(r, c - 1, index + 1)     # Left
            )

            # Backtrack: Restore the original character
            board[r][c] = temp

            # Return whether the word was found
            return found

        # Try starting from every cell
        for r in range(rows):
            for c in range(cols):

                # Start searching if first character matches
                if board[r][c] == word[0]:

                    if backtrack(r, c, 0):
                        return True

        # Word does not exist in the board
        return False


# Core Concept: The core concept of this problem is Backtracking (DFS). We start searching from every cell that matches the first character of the word. From each cell, we explore four directions: Up, Down, Left and Right. We mark visited cells with '#' to avoid using the same cell more than once in a single path. If a character does not match, we return False. After exploring, we restore the original character to backtrack and try another possible path.
