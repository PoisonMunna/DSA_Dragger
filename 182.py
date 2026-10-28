# 295 — Find Median from Data Stream

# The optimal approach is use a Max-Heap.
# Complexity: Time: O(log N) per insertion, Space: O(N)

import heapq

class MedianFinder:

    def __init__(self):
        # Max-Heap for the smaller half (negative values)
        self.small = []

        # Min-Heap for the larger half
        self.large = []

    def addNum(self, num):
        # Add to the smaller half
        heapq.heappush(self.small, -num)

        # Move the largest value of the smaller half
        # into the larger half
        heapq.heappush(
            self.large,
            -heapq.heappop(self.small)
        )

        # Balance the heaps
        if len(self.small) < len(self.large):
            heapq.heappush(
                self.small,
                -heapq.heappop(self.large)
            )

    def findMedian(self):
        # Odd number of elements
        if len(self.small) > len(self.large):
            return float(-self.small[0])

        # Even number of elements
        return (-self.small[0] + self.large[0]) / 2.0

# The core Ccncept is the smaller half is stored in a Max-Heap, while the larger half is stored in a Min-Heap. Negative values simulate a Max-Heap because Python's heapq is a Min-Heap. Balancing the heaps ensures that the median can be retrieved from their roots in constant time.