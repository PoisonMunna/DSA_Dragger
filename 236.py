# 743 – Network Delay Time

# Optimal Approach: Dijkstra's Algorithm – Min Heap (Priority Queue)
# Complexity: Time: O((V + E) log V), Space: O(V + E)

import heapq
from collections import defaultdict

class Solution(object):
    def networkDelayTime(self, times, n, k):

        # Stores the directed graph using an adjacency list
        graph = defaultdict(list)

        # Build the graph from the given edges
        for u, v, w in times:

            # Add destination and travel time
            graph[u].append((v, w))

        # Stores the shortest distance from source to each node
        dist = [float('inf')] * (n + 1)

        # Distance from source node to itself is 0
        dist[k] = 0

        # Initialize the min heap with source node
        heap = [(0, k)]

        # Process nodes using Dijkstra's Algorithm
        while heap:

            # Extract the node with the smallest distance
            currDist, node = heapq.heappop(heap)

            # Skip if a shorter distance is already found
            if currDist > dist[node]:
                continue

            # Explore all neighboring nodes
            for neighbor, weight in graph[node]:

                # Calculate the new distance
                newDist = currDist + weight

                # Check if a shorter path is found
                if newDist < dist[neighbor]:

                    # Update the shortest distance
                    dist[neighbor] = newDist

                    # Add the updated distance and node to the heap
                    heapq.heappush(heap, (newDist, neighbor))

        # Find the maximum shortest distance among all nodes
        result = max(dist[1:])

        # Return -1 if any node cannot be reached
        if result == float('inf'):
            return -1

        # Return the time required for all nodes to receive the signal
        return result

# The core concept is to find the minimum time required for a signal to reach all nodes in a network. Use Dijkstra's Algorithm with a Min Heap to calculate the shortest distance from the source node (k) to every other node. First, build a directed weighted graph using an adjacency list. Initialize all distances as infinity except the source node, whose distance is 0. Then repeatedly extract the node with the smallest distance from the heap and explore its neighbors. If a shorter path is found, update the distance and push the updated value into the heap. Finally, return the maximum shortest distance because the signal must reach every node. If any node remains unreachable, return -1.