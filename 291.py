# 1235 – Maximum Profit in Job Scheduling

# Optimal Approach: Dynamic Programming + Binary Search
# Complexity: Time: O(N log N), Space: O(N)

from bisect import bisect_right

class Solution(object):
    def jobScheduling(self, startTime, endTime, profit):

        # Combine and sort jobs by end time
        jobs = sorted(zip(startTime, endTime, profit),
                      key=lambda x: x[1])

        n = len(jobs)

        # Store sorted ending times
        ends = [job[1] for job in jobs]

        # Initialize DP array
        dp = [0] * (n + 1)

        # Traverse each job
        for i in range(1, n + 1):

            start, end, earning = jobs[i-1]

            # Find last non-overlapping job
            j = bisect_right(ends, start, 0, i-1)

            # Calculate maximum profit
            take = earning + dp[j]
            skip = dp[i-1]

            # Choose maximum profit
            dp[i] = max(take, skip)

        # Return maximum achievable profit
        return dp[n]

# Recurrence Relation:
# dp[i] = max(profit[i] + dp[j], dp[i-1])
# j = number of jobs ending at or before start[i]

# Base Case: dp[0] = 0

# Core Concept: The core concept is to use Dynamic Programming with Binary Search to maximize profit from non-overlapping jobs. Each job has a start time, end time, and profit. First, combine and sort all jobs according to their ending times. The DP array stores the maximum profit obtainable using the first i jobs. For every job, calculate two possibilities: take the current job by adding its profit to the best profit from compatible previous jobs, or skip it and retain the previous maximum profit. Binary Search using bisect_right() efficiently finds the last compatible job. Finally, return dp[n].