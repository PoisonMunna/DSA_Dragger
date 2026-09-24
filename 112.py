# 74. Search a 2D Matrix

# Time Complexity: O(log (m x n)), Space Complexity: O(1)
# The optimal approach is Binary Search

class Solution(object):
    def searchMatrix(self, matrix, target):
        m, n = len(matrix), len(matrix[0])  # rows= length of matrix & columns= number of length of each rows of matrix
        left, right = 0, m * n - 1 # right = size of matrix 

        while left <= right:
            mid = (left + right) // 2
            value = matrix[mid // n][mid % n] # division for rows and modulus for columns

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False

# The core concept is treat the 2D matrix as a single sorted 1D array using index conversion. Use mid // n to get the row and mid % n to get the column. Binary search eliminates half of the matrix search space in each iteration.