# 11. Container With Most Water

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.
# Calculate area -> Save maximum -> Move the shorter side

class Solution:
    def maxArea(self, height):
        left = 0 # left pointer
        right = len(height) - 1 # right pointer
        max_area = 0

        while left < right:
            width = right - left
            h = min(height[left], height[right]) # minimum of both height

            area = width * h
            max_area = max(max_area, area) # store maxm. area

            if height[left] < height[right]: # move smaller height pointer
                left += 1
            else:
                right -= 1

        return max_area

# The core concept is to use two pointers at both ends and calculate the area using min(height[left], height[right]) × width. Move the shorter pointer inward, because the shorter line limits the water; continue until both pointers meet.
