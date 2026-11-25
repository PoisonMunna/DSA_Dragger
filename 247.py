# 1129 – Shortest Path with Alternating Colors

# Optimal Approach: Breadth First Search (BFS) + State Tracking + Visited Set
# Complexity: Time: O(V + E), Space: O(V + E)

from collections import deque

class Solution(object):
    def shortestAlternatingPaths(self, n, redEdges, blueEdges):

        # Initialize the adjacency list for red and blue edges
        graph = [[] for _ in range(n)]

        # Add all red edges to the graph
        for u, v in redEdges:

            # Store the destination node with red color
            graph[u].append((v, 0))

        # Add all blue edges to the graph
        for u, v in blueEdges:

            # Store the destination node with blue color
            graph[u].append((v, 1))

        # Initialize the result array with -1
        result = [-1] * n

        # Initialize the BFS queue with the starting node
        queue = deque([(0, 0), (0, 1)])

        # Mark the starting node with both possible previous colors as visited
        visited = set([(0, 0), (0, 1)])

        # Initialize the shortest path distance
        distance = 0

        # Traverse the graph using BFS
        while queue:

            # Process all nodes at the current BFS level
            for _ in range(len(queue)):

                # Remove the current node and previous edge color
                node, prevColor = queue.popleft()

                # Store the shortest distance for the current node
                if result[node] == -1:
                    result[node] = distance

                # Explore all neighboring nodes
                for neighbor, color in graph[node]:

                    # Check whether the next edge has a different color
                    if color != prevColor:

                        # Check whether this node and color combination is not visited
                        if (neighbor, color) not in visited:

                            # Mark the node and color combination as visited
                            visited.add((neighbor, color))

                            # Add the neighboring node to the BFS queue
                            queue.append((neighbor, color))

            # Increase the distance after processing one BFS level
            distance += 1

        # Return the shortest alternating path distances
        return result

# The core concept is to find the shortest path from node 0 to every other node while alternating between red and blue edges. First, create an adjacency list that stores each destination node along with its edge color. Then initialize BFS with both possible starting colors because the first edge can be either red or blue. Maintain a visited set using both the node and the edge color because the same node can be visited with different previous colors. During BFS, only explore edges whose color is different from the previous edge color. Process the queue level by level to calculate the shortest distance. Finally, return the shortest distance for every node, using -1 for unreachable nodes.