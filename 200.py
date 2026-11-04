# 2406. Divide Intervals Into Minimum Number of Groups

# The optimal approach is Min Heap + Greedy
# Complexity: Time : O(n logn) , Space : O(n)


import heapq

class Solution:
    def minGroups(self, intervals):
        intervals.sort()

        heap = []

        for start, end in intervals:

            # Reuse a group if its interval has ended
            if heap and heap[0] < start:
                heapq.heappop(heap)

            # Assign current interval to a group
            heapq.heappush(heap, end)

        return len(heap)

# Sort intervals by starting time and use a min heap to track the ending times of groups. If the earliest ending time is strictly smaller than the current starting time, reuse that group; otherwise, create a new group. The final heap size gives the minimum number of groups required.