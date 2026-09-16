# 84. Largest Rectangle in Histogram

# Time Complexity: O(n) , Space Complexity: O(n)
# The optimal approach is Monotonic Increasing Stack

class Solution(object):
    def largestRectangleArea(self, heights):
        stack = []
        ans = 0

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

# The core concept is to use a monotonic increasing stack to find the maximum rectangle for each histogram bar. When a smaller bar appears, pop taller bars and calculate their possible width using the current index and the previous smaller bar. This allows the maximum area to be found in O(n) time
    