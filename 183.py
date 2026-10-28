# 703 — Kth Largest Element in a Stream

# The Optimal Approach is Maintain a Min-Heap.
# Complexity: Time: O(N log K), Space: O(K)

import heapq

class KthLargest:

    def __init__(self, k, nums):
        self.k = k
        self.heap = nums

        # Convert the list into a Min-Heap
        heapq.heapify(self.heap)

        # Keep only the k largest elements
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val):
        # Insert the new value
        heapq.heappush(self.heap, val)

        # Remove the smallest if size exceeds k
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        # Root is the kth-largest element
        return self.heap[0]

# The core concept is a fixed-size Min-Heap efficiently tracks the k largest elements encountered so far. Whenever a new value arrives, it is inserted, and the smallest value is removed if the heap exceeds size k. The root then represents the kth-largest element in the stream.