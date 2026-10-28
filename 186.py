# 1167. Minimum Cost to Connect Sticks

# The optimal approach is to use a Min-Heap.
# Complexity: Time: O(N log N), Space: O(N)

import heapq

class Solution:
    def connectSticks(self, sticks):
        # Convert the list into a Min-Heap
        heapq.heapify(sticks)

        total_cost = 0

        # Continue until one combined stick remains
        while len(sticks) > 1:
            # Remove the two shortest sticks
            first = heapq.heappop(sticks)
            second = heapq.heappop(sticks)

            # Calculate the cost of connecting them
            cost = first + second
            total_cost += cost

            # Insert the combined stick back into the heap
            heapq.heappush(heap, cost)

        return total_cost

# The Core Concept is greedy strategy is to always combine the two shortest available sticks. A Min-Heap makes retrieving these sticks efficient, and each combined stick is inserted back for future operations. This approach minimizes the total cost of connecting all the sticks.