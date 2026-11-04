# 1288. Remove Covered Intervals

# The optimal approach is Sorting + Greedy
# Complexity: Time : O(n logn) , Space : O(1)


class Solution:
    def removeCoveredIntervals(self, intervals):
        intervals.sort(key=lambda x: (x[0], -x[1]))

        count = 0
        max_end = float('-inf')

        for start, end in intervals:
            if end > max_end:
                count += 1
                max_end = end

        return count

# Sort intervals by starting point in ascending order and ending point in descending order. Maintain the maximum ending point encountered so far. If the current ending point is greater, the interval is not covered; otherwise, it is covered by a previous interval.