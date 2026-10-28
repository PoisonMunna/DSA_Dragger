# 215. Kth Largest Element in an Array

# The Optimal Approach is use a Min-Heap.
# Complexity: Time: O(N log K), Space: O(K)

import heapq

class Solution:
    def findKthLargest(self, nums, k):
        heap = []

        # Maintain a heap of the k largest elements
        for num in nums:
            heapq.heappush(heap, num)

            # Remove the smallest if size exceeds k
            if len(heap) > k:
                heapq.heappop(heap)

        # Root is the kth-largest element
        return heap[0]

# The core concept is a Min-Heap keeps the smallest element at its root. By maintaining exactly k elements, we discard smaller values whenever necessary. After processing all elements, the root is the kth-largest element in the array.