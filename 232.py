# 785 – Is Graph Bipartite?

# Optimal Approach: Breadth-First Search (BFS) – Graph Coloring
# Complexity: Time: O(V + E), Space: O(V)

from collections import deque

class Solution(object):
    def isBipartite(self, graph):

        # Get the number of vertices in the graph
        n = len(graph)

        # Stores the color assigned to each vertex
        # -1 means unvisited, 0 and 1 are two different colors
        color = [-1] * n

        # Traverse every vertex to handle disconnected components
        for i in range(n):

            # Check if the current vertex is not visited
            if color[i] == -1:

                # Initialize the BFS queue
                queue = deque([i])

                # Assign the first color to the starting vertex
                color[i] = 0

                # Process vertices using BFS
                while queue:

                    # Remove the front vertex from the queue
                    node = queue.popleft()

                    # Traverse all neighboring vertices
                    for neighbor in graph[node]:

                        # Check if the neighbor is not visited
                        if color[neighbor] == -1:

                            # Assign the opposite color to the neighbor
                            color[neighbor] = 1 - color[node]

                            # Add the neighbor to the queue
                            queue.append(neighbor)

                        # Check if adjacent vertices have the same color
                        elif color[neighbor] == color[node]:

                            # Graph is not bipartite
                            return False

        # Return True if all vertices can be colored successfully
        return True

# The core concept is to determine whether a graph can be divided into two groups such that no two adjacent vertices belong to the same group. Use BFS to traverse the graph and assign two different colors (0 and 1) to neighboring vertices. Whenever a vertex is visited, assign its neighbor the opposite color using 1 - color[node]. If two adjacent vertices have the same color, the graph is not bipartite, so return False. Traverse every vertex to handle disconnected components. If all vertices can be colored without conflicts, return True.