# 435. Non-overlapping Intervals

# Optimal Approach: Sorting by End Time + Greedy
# Complexity: Time: O(n log n), Space: O(1) auxiliary

class Solution:
    def eraseOverlapIntervals(self, intervals):
        # Sort intervals by ending time
        intervals.sort(key=lambda x: x[1])

        count = 0
        prev_end = float('-inf')

        for start, end in intervals:
            # If intervals overlap, remove current interval
            if start < prev_end:
                count += 1
            else:
                # Keep the interval with earliest ending time
                prev_end = end

        return count

# Sort intervals by their ending time and always prefer the interval that finishes earliest. If the next interval overlaps with the previous selected interval, remove it; otherwise, keep it. This greedy strategy maximizes the number of non-overlapping intervals.