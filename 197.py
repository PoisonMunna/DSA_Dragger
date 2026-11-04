# 253. Meeting Rooms II

# The optimal approach is Min Heap
# Complexity: Time : O(n logn) , Space : O(n)


import heapq

class Solution:
    def minMeetingRooms(self, intervals):
        if not intervals:
            return 0

        intervals.sort()

        heap = []

        for start, end in intervals:

            # Reuse available rooms
            if heap and heap[0] <= start:
                heapq.heappop(heap)

            heapq.heappush(heap, end)

        return len(heap)

# Use a min heap to store the ending times of ongoing meetings. For every new meeting, check whether the earliest meeting has finished; if yes, reuse that room. Otherwise, allocate another room. The maximum heap size represents the minimum number of rooms required.