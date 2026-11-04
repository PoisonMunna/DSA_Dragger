# 56. Merge Intervals

# The optimal approach is Sorting + Merging
# Complexity: Time : O(n logn) , Space : O(n)


class Solution:
    def merge(self, intervals):
        intervals.sort()
        result = []

        for start, end in intervals:
            if not result or start > result[-1][1]:
                result.append([start, end])
            else:
                result[-1][1] = max(result[-1][1], end)

        return result

# Sort intervals by their starting time. Traverse each interval and compare its start with the ending point of the last merged interval. If they overlap, merge them using max() to update the ending point; otherwise, add a new interval.