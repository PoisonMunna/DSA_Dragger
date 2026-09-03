# 42. Trapping Rain Water

# Time Complexity: O(n), Space Complexity: O(1)
# The optimal approach is to use the two-pointer.

class Solution:
    def trap(self, height):
        left = 0 # left pointer
        right = len(height) - 1 # right pointer

        left_max = 0 # for left max value
        right_max = 0 # for right max value
        water = 0

        while left < right:
            if height[left] <= height[right]: # normal check h(left) <= h(right)
                if height[left] >= left_max: # if left_max smaller than left update left max
                    left_max = height[left]
                else:
                    water += left_max - height[left] # else add water
                left += 1  # left pointer shift forward
            else:                         # if h(left) > h(right)
                if height[right] >= right_max: # if right_max bigger than right update right max
                    right_max = height[right] 
                else:
                    water += right_max - height[right] # else add water
                right -= 1 # right pointer shift backward

        return water

# The core concept is at each position, water depends on the smaller boundary. Keep track of left_max and right_max, process the side with the smaller height, and add the difference between its maximum boundary and current height.