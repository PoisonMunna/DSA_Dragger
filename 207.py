# 452. Minimum Number of Arrows to Burst Balloons

# Optimal Approach: Sorting by End Time + Greedy
# Complexity: Time: O(n log n), Space: O(1) auxiliary

class Solution:
    def findMinArrowShots(self, points):
        if not points:
            return 0

        # Sort balloons by ending coordinate
        points.sort(key=lambda x: x[1])

        arrows = 1
        arrow_pos = points[0][1]

        for start, end in points[1:]:
            # If balloon starts after current arrow position
            if start > arrow_pos:
                arrows += 1
                arrow_pos = end

        return arrows

# Sort balloons by their ending coordinates and shoot the first arrow at the earliest ending point. If the next balloon starts after the current arrow position, another arrow is required. Otherwise, the existing arrow can burst that balloon too.