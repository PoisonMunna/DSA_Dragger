# 502. IPO

# The optimal approach is to use Sorting and a Max-Heap.
# Complexity: Time: O(N log N + K log N), Space: O(N)

import heapq

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):

        # Combine each project's required capital and profit
        # Each tuple is (required capital, profit)
        projects = sorted(zip(capital, profits))

        # Python uses a min-heap.
        # Negative profits allow us to simulate a max-heap.
        heap = []

        # Index for projects not yet added to the heap
        i = 0
        n = len(projects)

        # Select at most k projects
        for _ in range(k):

            # Add all projects that can be afforded
            # using the current available capital
            while i < n and projects[i][0] <= w:

                profit = projects[i][1]

                # Store negative profit for max-heap behavior
                heapq.heappush(heap, -profit)

                i += 1

            # If no project is affordable, stop
            if not heap:
                break

            # Select the affordable project with maximum profit
            # Negate again to recover the actual profit
            w -= heapq.heappop(heap)

            # Updated w represents the new available capital

        # Return the maximum capital after selecting projects
        return w

# The core concept is Sorting + Max-Heap. Sort projects by their required capital and add all currently affordable projects to a heap. Select the project with the highest profit, update the available capital, and repeat up to k times. This greedily maximizes the final capital.