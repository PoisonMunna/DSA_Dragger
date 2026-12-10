# Problem 289: Game of Life

# Optimal Approach: In-place State Encoding
# Complexity: Time: O(m × n), Space: O(1)

class Solution:
    def gameOfLife(self, board):
        rows, cols = len(board), len(board[0])

        # Eight possible neighboring directions
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]

        # Calculate live neighbors for every cell
        for i in range(rows):
            for j in range(cols):
                live = 0

                for dx, dy in directions:
                    x, y = i + dx, j + dy

                    if 0 <= x < rows and 0 <= y < cols:
                        if board[x][y] in (1, 2):
                            live += 1

                # 1 = Originally alive
                # 2 = Alive -> Dead
                # 3 = Dead -> Alive

                if board[i][j] == 1:
                    if live < 2 or live > 3:
                        board[i][j] = 2

                elif live == 3:
                    board[i][j] = 3

        # Convert temporary states into final states
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == 3:
                    board[i][j] = 1

# Core Concept: Every cell depends on its eight neighbors. The challenge is updating the board without affecting the original states needed by other cells. We use temporary values: 2 represents alive-to-dead and 3 represents dead-to-alive. While counting neighbors, both 1 and 2 are treated as originally alive. Finally, we convert temporary values into their new states.