# 399 – Evaluate Division

# Optimal Approach: Depth-First Search (DFS) – Weighted Graph
# Complexity: Time: O((N + Q) × (V + E)), Space: O(V + E)

from collections import defaultdict

class Solution(object):
    def calcEquation(self, equations, values, queries):

        # Stores the graph using an adjacency list
        graph = defaultdict(list)

        # Build the weighted graph
        for (a, b), value in zip(equations, values):

            # Add the forward relationship a / b
            graph[a].append((b, value))

            # Add the reverse relationship b / a
            graph[b].append((a, 1 / value))

        # DFS function to calculate division between two variables
        def dfs(start, end, visited):

            # Check if either variable does not exist
            if start not in graph or end not in graph:
                return -1.0

            # If both variables are the same
            if start == end:
                return 1.0

            # Mark the current variable as visited
            visited.add(start)

            # Explore all connected variables
            for neighbor, weight in graph[start]:

                # Visit only unvisited variables
                if neighbor not in visited:

                    # Recursively calculate the division
                    result = dfs(neighbor, end, visited)

                    # Check if a valid path is found
                    if result != -1.0:

                        # Multiply edge weights to get the final result
                        return weight * result

            # Return -1 if no valid path exists
            return -1.0

        # Stores answers for all queries
        result = []

        # Process each query
        for a, b in queries:

            # Create a new visited set for each query
            visited = set()

            # Calculate the division using DFS
            answer = dfs(a, b, visited)

            # Store the answer
            result.append(answer)

        # Return all query results
        return result

# The core concept is to evaluate division equations using a Weighted Graph. Each variable represents a node, and each division equation represents a weighted edge. For example, if a / b = 2, create an edge from a to b with weight 2 and an edge from b to a with weight 1/2. For every query, use DFS to find a path from the source variable to the destination variable. Multiply the edge weights along the path to calculate the division result. If either variable does not exist or no valid path is found, return -1.0. If both variables are the same and exist in the graph, return 1.0.