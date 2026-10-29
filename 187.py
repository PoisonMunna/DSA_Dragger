# 378. Kth Smallest Element in a Sorted Matrix

# The optimal approach is to use Binary Search on Answer.
# Complexity: Time: O(N * log(max_value - min_value)), Space: O(1)

class Solution:
    def kthSmallest(self, matrix, k):

        # Get the matrix dimensions
        n = len(matrix)

        # Minimum and maximum possible answers
        low = matrix[0][0]
        high = matrix[n - 1][n - 1]

        # Binary search on the possible answer values
        while low < high:
            mid = (low + high) // 2

            # Count elements <= mid
            count = 0

            # Start from the bottom-left corner
            row, col = n - 1, 0

            while row >= 0 and col < n:

                if matrix[row][col] <= mid:

                    # All elements above the current element
                    # in this column are also <= mid
                    count += row + 1

                    # Move to the next column
                    col += 1

                else:
                    # Current element is too large
                    # Move upward to find smaller elements
                    row -= 1

            # If fewer than k elements are <= mid,
            # the answer must be greater than mid
            if count < k:
                low = mid + 1

            else:
                # The kth smallest value is mid or smaller
                high = mid

        # low == high, which is the kth smallest value
        return low

# The core concept is Binary Search on Answer. Instead of sorting the entire matrix, binary-search the possible value range and count how many elements are less than or equal to the middle value. If the count is less than k, search higher; otherwise, search lower.