# 133 – Clone Graph

# Optimal Approach: Depth-First Search (DFS) + Hash Map
# Complexity: Time: O(V + E), Space: O(V)

class Solution(object):
    def cloneGraph(self, node):

        # If the given node is empty
        if not node:
            return None

        # Stores original nodes and their corresponding cloned nodes
        visited = {}

        # DFS function to clone the graph
        def dfs(node):

            # If the node is already cloned, return its clone
            if node in visited:
                return visited[node]

            # Create a new clone of the current node
            clone = Node(node.val)

            # Store the original node and its clone
            visited[node] = clone

            # Traverse all neighboring nodes
            for neighbor in node.neighbors:

                # Clone each neighbor and connect it to the current clone
                clone.neighbors.append(dfs(neighbor))

            # Return the cloned node
            return clone

        # Start DFS from the given node
        return dfs(node)

# The core concept is to create a deep copy of a connected graph using DFS and a Hash Map. The Hash Map stores each original node and its corresponding cloned node. Whenever DFS visits a node, it first checks whether the node is already cloned. If it is, return the existing clone to avoid duplicate nodes and infinite recursion caused by cycles. Otherwise, create a new node, store it in the Hash Map, recursively clone all its neighbors, and connect them to the cloned node. Finally, return the cloned graph.