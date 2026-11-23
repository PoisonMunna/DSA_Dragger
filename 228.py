# 733 – Flood Fill

# Optimal Approach: Depth-First Search (DFS) – Flood Fill Algorithm
# Complexity: Time: O(m × n), Space: O(m × n)

class Solution(object):
    def floodFill(self, image, sr, sc, color):

        # Get the number of rows and columns
        rows = len(image)
        cols = len(image[0])

        # Store the original color of the starting pixel
        originalColor = image[sr][sc]

        # If the original color is already the new color
        if originalColor == color:
            return image

        # DFS function to explore connected pixels
        def dfs(r, c):

            # Check if the current position is outside the image
            if r < 0 or c < 0 or r >= rows or c >= cols:
                return

            # Stop if the current pixel has a different color
            if image[r][c] != originalColor:
                return

            # Change the current pixel to the new color
            image[r][c] = color

            # Explore the four adjacent directions
            dfs(r - 1, c)  # Up
            dfs(r + 1, c)  # Down
            dfs(r, c - 1)  # Left
            dfs(r, c + 1)  # Right

        # Start DFS from the given starting pixel
        dfs(sr, sc)

        # Return the modified image
        return image

# The core concept is to change the color of all connected pixels having the same original color as the starting pixel. First, store the original color of the starting pixel. Then apply DFS from the starting position and explore all four adjacent directions (up, down, left, right). If a pixel has the same original color, change it to the new color and continue exploring its neighbors. Stop when a pixel is outside the image or has a different color. Finally, return the modified image.