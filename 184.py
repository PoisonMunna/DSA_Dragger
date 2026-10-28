# 973 — K Closest Points to Origin

# The optimal approach is use a Max-Heap
# Complexity: Time: O(N log K), Space: O(K)

import heapq

class Solution:
    def kClosest(self, points, k):
        heap = []

        for x, y in points:
            # Calculate squared distance from origin
            distance = x * x + y * y

            # Negative distance simulates a Max-Heap
            heapq.heappush(heap, (-distance, x, y))

            # Remove the farthest point if size exceeds k
            if len(heap) > k:
                heapq.heappop(heap)

        # Return the k closest points
        return [[x, y] for _, x, y in heap]

# The Core Concept is the squared Euclidean distance x² + y² is sufficient to compare points without calculating square roots. A Max-Heap keeps the farthest selected point at its root, allowing it to be removed when a closer point is found. The remaining k points are the closest to the origin.