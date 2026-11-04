# 252. Meeting Rooms

# The optimal approach is Sorting + Overlap
# Complexity: Time : O(n logn) , Space : O(1)


class Solution:
    def canAttendMeetings(self, intervals):
        intervals.sort()

        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:
                return False

        return True

# Sort meetings according to their starting times and compare consecutive meetings. If the current meeting starts before the previous meeting ends, they overlap, meaning one person cannot attend both. If no overlap exists, return True.