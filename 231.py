# 547 – Number of Provinces

# Optimal Approach: Depth-First Search (DFS) – Graph Traversal
# Complexity: Time: O(n²), Space: O(n)

class Solution(object):
    def findCircleNum(self, isConnected):

        # Get the number of cities
        n = len(isConnected)

        # Stores the number of provinces
        count = 0

        # Stores visited cities
        visited = set()

        # DFS function to explore connected cities
        def dfs(city):

            # Mark the current city as visited
            visited.add(city)

            # Traverse all cities connected to the current city
            for neighbor in range(n):

                # Check if cities are directly connected
                if isConnected[city][neighbor] == 1:

                    # Visit the neighbor if not already visited
                    if neighbor not in visited:
                        dfs(neighbor)

        # Traverse every city
        for city in range(n):

            # Check if the city has not been visited
            if city not in visited:

                # Found a new province
                count += 1

                # Explore all cities in this province
                dfs(city)

        # Return the total number of provinces
        return count

# The core concept is to count the number of connected components (provinces) in a graph. Each city represents a node, and a direct connection between two cities represents an edge. Traverse every city and check whether it has already been visited. If it has not been visited, increment the province count and apply DFS to explore all cities connected to it. Mark every visited city so it is not counted again. Continue until all cities have been visited. Finally, return the total number of provinces.