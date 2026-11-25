# 1466 – Reorder Routes to Make All Paths Lead to the City Zero

# Optimal Approach: Depth First Search (DFS) + Adjacency List + Direction Tracking
# Complexity: Time: O(V + E), Space: O(V + E)

class Solution(object):
    def minReorder(self, n, connections):

        # Initialize the adjacency list for all cities
        graph = [[] for _ in range(n)]

        # Traverse all directed connections
        for u, v in connections:

            # Add the original direction with cost 1
            graph[u].append((v, 1))

            # Add the reverse direction with cost 0
            graph[v].append((u, 0))

        # Initialize the visited array
        visited = [False] * n

        # Initialize the number of roads to reverse
        changes = [0]

        # DFS function to traverse all connected cities
        def dfs(node):

            # Mark the current city as visited
            visited[node] = True

            # Traverse all neighboring cities
            for neighbor, cost in graph[node]:

                # Check whether the neighboring city is already visited
                if not visited[neighbor]:

                    # Add the cost if the road points away from city zero
                    changes[0] += cost

                    # Recursively visit the neighboring city
                    dfs(neighbor)

        # Start DFS from city zero
        dfs(0)

        # Return the minimum number of roads to reverse
        return changes[0]

# The core concept is to make every city reachable from city zero by reversing the minimum number of roads. First, create an adjacency list and store the original direction with cost 1 and the reverse direction with cost 0. Then perform DFS starting from city zero. Whenever DFS visits an unvisited neighboring city, add its cost to the total changes. If the original road points away from city zero, its direction must be reversed. If it already points toward city zero, no change is required. Finally, return the total number of roads that must be reversed.