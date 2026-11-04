# 759. Employee Free Time

# The optimal approach is Sorting + Merging
# Complexity: Time : O(n logn) , Space : O(n)


class Solution:
    def employeeFreeTime(self, schedule):
        intervals = []

        # Flatten all employee schedules
        for employee in schedule:
            for interval in employee:
                intervals.append((interval.start, interval.end))

        if not intervals:
            return []

        intervals.sort()

        result = []
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:

            # Found free time
            if start > prev_end:
                result.append(Interval(prev_end, start))

            prev_end = max(prev_end, end)

        return result

# Combine all employees working intervals into one list and sort them by starting time. Merge overlapping busy intervals while tracking the previous ending point. Whenever the next interval starts after the previous ending point, the gap represents employees free time.