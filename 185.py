# 1046. Last Stone Weight 

# The optimal approach is to use a Max-Heap.
# Complexity: Time: O(N log N), Space: O(N)

import heapq

class Solution:
    def lastStoneWeight(self, stones):
        # Convert weights into negative values for a Max-Heap
        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        # Continue until at most one stone remains
        while len(heap) > 1:
            # Remove the two heaviest stones
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)

            # Insert the remaining weight if different
            if first != second:
                heapq.heappush(heap, -(first - second))

        # Return the remaining weight, or zero
        return -heap[0] if heap else 0

# The core concept is to use a Max-Heap allows efficient access to the two heaviest stones. Their difference represents the remaining stone after they collide. Repeating this process until at most one stone remains gives the final weight.