# 797 – All Paths From Source to Target

# Optimal Approach: Depth-First Search (DFS) – Backtracking
# Complexity: Time: O(2^V × V), Space: O(V) excluding output

class Solution(object):
    def allPathsSourceTarget(self, graph):

        # Get the number of vertices in the graph
        n = len(graph)

        # Stores all possible paths from source to target
        result = []

        # Stores the current path
        path = [0]

        # DFS function to explore all possible paths
        def dfs(node):

            # Check if the target node is reached
            if node == n - 1:

                # Add a copy of the current path to the result
                result.append(path[:])

                # Stop exploring this path
                return

            # Traverse all neighboring nodes
            for neighbor in graph[node]:

                # Add the neighbor to the current path
                path.append(neighbor)

                # Recursively explore the neighbor
                dfs(neighbor)

                # Remove the last node to backtrack
                path.pop()

        # Start DFS from source node 0
        dfs(0)

        # Return all possible paths
        return result

# The core concept is to find all possible paths from the source node (0) to the target node (n - 1) using DFS and Backtracking. Start with node 0 and explore each neighboring node recursively. Whenever the target node is reached, store a copy of the current path in the result list. After exploring a neighbor, remove it from the current path using path.pop() to backtrack and explore other possible paths. Since the graph is a Directed Acyclic Graph (DAG), DFS can explore all paths without getting stuck in cycles. Finally, return all possible paths.