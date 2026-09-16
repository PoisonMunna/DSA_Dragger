# 85. Maximal Rectangle

# Time Complexity: O(rows × cols), Space Complexity: O(cols)
# The optimal approach is Binary Matrix + Histogram of consecutive 1s + LeetCode 84 approach

class Solution(object):
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0

        cols = len(matrix[0])
        heights = [0] * cols
        ans = 0

        for row in matrix:

            # Build histogram
            for j in range(cols):
                if row[j] == "1":
                    heights[j] += 1
                else:
                    heights[j] = 0

            # LeetCode 84
            stack = []

            for i, h in enumerate(heights + [0]):

                while stack and heights[stack[-1]] > h:
                    height = heights[stack.pop()]

                    if stack:
                        width = i - stack[-1] - 1
                    else:
                        width = i

                    ans = max(ans, height * width)

                stack.append(i)

        return ans

# The core concept is to convert each row of the binary matrix into a histogram of consecutive 1s and apply the LeetCode 84 approach on every row. Update heights when encountering 1 and reset them to 0 for 0. The maximum histogram area across all rows is the answer, giving O(rows × columns) time.