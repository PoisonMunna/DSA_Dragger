# 685 – Redundant Connection II

# Optimal Approach: Union Find (Disjoint Set Union – DSU) + Cycle Detection
# Complexity: Time: O(E × α(V)), Space: O(V)

class Solution(object):
    def findRedundantDirectedConnection(self, edges):

        # Get the number of nodes
        n = len(edges)

        # Stores the parent of each node
        parent = [0] * (n + 1)

        # Stores the first edge causing two parents
        candidate1 = None

        # Stores the second edge causing two parents
        candidate2 = None

        # Check for a node having two parents
        for u, v in edges:

            # If the destination node already has a parent
            if parent[v] != 0:

                # Store the first incoming edge
                candidate1 = [parent[v], v]

                # Store the second incoming edge
                candidate2 = [u, v]

                # Skip the second edge during cycle detection
                break

            # Assign the parent of the destination node
            parent[v] = u

        # Initialize the DSU parent array
        dsu = [i for i in range(n + 1)]

        # Find function with path compression
        def find(x):

            # Find the root parent of the node
            if dsu[x] != x:
                dsu[x] = find(dsu[x])

            # Return the root parent
            return dsu[x]

        # Union function to connect two nodes
        def union(u, v):

            # Find the root parents of both nodes
            rootU = find(u)
            rootV = find(v)

            # Check if both nodes already belong to the same component
            if rootU == rootV:
                return False

            # Merge the two components
            dsu[rootV] = rootU

            # Return True after successful union
            return True

        # Traverse all edges to detect a cycle
        for u, v in edges:

            # Skip the second parent edge if it exists
            if candidate2 == [u, v]:
                continue

            # Check whether the edge creates a cycle
            if not union(u, v):

                # If no two-parent conflict exists, return cycle edge
                if candidate1 is None:
                    return [u, v]

                # Otherwise, return the first parent edge
                return candidate1

        # If no cycle exists after skipping candidate2
        return candidate2

# The core concept is to find the redundant directed edge that must be removed to make the graph a rooted tree. There are two possible problems: a node may have two parents, or the graph may contain a cycle. First, check whether any node has two incoming edges and store both candidate edges. Then use Union Find (DSU) to detect cycles while temporarily skipping the second candidate edge. If a cycle still exists, return the first candidate edge because it is responsible for the cycle. If no cycle exists, return the second candidate edge. If no node has two parents, return the edge that directly creates a cycle. This handles all possible cases.