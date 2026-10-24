# 212. Word Search II

# The optimal approach is Trie + Backtracking (DFS)
# Complexity: Time: O(s), space: O(S) where S is total number of characters across all words.

class Solution:
    def findWords(self, board, words):
        # Build a Trie containing all target words.
        root = {}

        for word in words:
            node = root

            for ch in word:
                node = node.setdefault(ch, {})

            # Store the complete word at its terminal node.
            node["$"] = word

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r, c, node):
            ch = board[r][c]

            # Stop if this character is not a valid Trie prefix.
            if ch not in node:
                return

            child = node[ch]

            # Found a complete word.
            if "$" in child:
                result.append(child.pop("$"))

            # Mark the current cell as visited.
            board[r][c] = "#"

            # Explore the four adjacent cells.
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != "#"):
                    dfs(nr, nc, child)

            # Restore the original board character.
            board[r][c] = ch

            # Remove exhausted Trie branches.
            if not child:
                node.pop(ch)

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result

# The core concept is Trie + DFS + Backtracking. Search for multiple words in a character grid by exploring adjacent cells, using a Trie to efficiently identify valid prefixes and avoid unnecessary searches.