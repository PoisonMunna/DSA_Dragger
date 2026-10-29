# 373. Find K Pairs with Smallest Sums

# The optimal approach is to use a Min-Heap.
# Complexity: Time: O(K * log(min(K, N))), Space: O(min(K, N)), N = len(nums1)

import heapq

class Solution:
    def kSmallestPairs(self, nums1, nums2, k):

        # Handle empty arrays and invalid k
        if not nums1 or not nums2 or k == 0:
            return []

        # Each heap entry contains:
        # (sum of pair, index in nums1, index in nums2)

        # Initially, pair each of the first k elements
        # of nums1 with the first element of nums2
        heap = [
            (nums1[i] + nums2[0], i, 0)
            for i in range(min(k, len(nums1)))
        ]

        # Convert the list into a min-heap
        heapq.heapify(heap)

        result = []

        # Extract pairs in increasing order of their sums
        while heap and len(result) < k:

            # Get the pair with the smallest sum
            total, i, j = heapq.heappop(heap)

            # Add the actual pair to the answer
            result.append([nums1[i], nums2[j]])

            # Move to the next element in nums2
            # while keeping the same element from nums1
            if j + 1 < len(nums2):

                # Insert the next candidate pair
                heapq.heappush(
                    heap,
                    (nums1[i] + nums2[j + 1], i, j + 1)
                )

        # Return at most k pairs
        return result

# The core concept is a Min-Heap. Initially, insert candidate pairs formed using the first element of the second array. Repeatedly extract the pair with the smallest sum and add the next candidate from the same row. This avoids generating all possible pairs.