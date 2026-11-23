# 684 – Redundant Connection

# Optimal Approach: Union Find (Disjoint Set Union – DSU)
# Complexity: Time: O(E × α(V)), Space: O(V)

class Solution(object):
    def findRedundantConnection(self, edges):

        # Get the number of nodes
        n = len(edges)

        # Initialize the parent array
        parent = [i for i in range(n + 1)]

        # Initialize the rank array
        rank = [1] * (n + 1)

        # Find function with path compression
        def find(x):

            # If the node is not its own parent
            if parent[x] != x:

                # Recursively find the root parent
                parent[x] = find(parent[x])

            # Return the root parent
            return parent[x]

        # Union function to connect two components
        def union(x, y):

            # Find the root parents of both nodes
            rootX = find(x)
            rootY = find(y)

            # Check if both nodes already belong to the same component
            if rootX == rootY:
                return False

            # Attach the smaller rank tree to the larger rank tree
            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY

            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX

            else:
                # Connect one root to the other
                parent[rootY] = rootX

                # Increase the rank after merging equal-rank trees
                rank[rootX] += 1

            # Return True after successfully merging components
            return True

        # Traverse all edges
        for u, v in edges:

            # If union fails, the edge creates a cycle
            if not union(u, v):

                # Return the redundant edge
                return [u, v]
            
# The core concept is to find the edge that creates a cycle in an undirected graph using Union Find (DSU). Initially, every node belongs to its own separate component. The find() function identifies the root parent of a node using path compression, while the union() function combines two different components using union by rank. Traverse every edge and check whether its two endpoints already have the same root parent. If they do, both nodes are already connected, so adding this edge creates a cycle. Therefore, return that edge as the redundant connection. Otherwise, merge the two components and continue.
