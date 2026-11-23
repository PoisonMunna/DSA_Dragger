# 944 – Delete Columns to Make Sorted

# Optimal Approach: Greedy Algorithm (Column-wise Traversal)
# Complexity: Time: O(m × n), Space: O(1)

class Solution(object):
    def minDeletionSize(self, strs):

        # Get the number of rows and columns
        rows = len(strs)
        cols = len(strs[0])

        # Stores the number of columns to delete
        count = 0

        # Traverse each column
        for c in range(cols):

            # Check characters from top to bottom
            for r in range(1, rows):

                # Check if the current character is smaller
                # than the character in the previous row
                if strs[r][c] < strs[r - 1][c]:

                    # Mark this column for deletion
                    count += 1

                    # Stop checking the current column
                    break

        # Return the total number of deleted columns
        return count

# The core concept is to find columns that are not sorted in lexicographical order from top to bottom. Traverse each column and compare every character with the character directly above it. If the current character is smaller than the previous character, the column is unsorted and must be deleted. Increment the deletion count and move to the next column. Finally, return the total number of columns that need to be deleted.