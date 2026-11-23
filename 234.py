# 802 – Find Eventual Safe States

# Optimal Approach: Depth-First Search (DFS) – Cycle Detection
# Complexity: Time: O(V + E), Space: O(V)

class Solution(object):
    def eventualSafeNodes(self, graph):

        # Get the number of vertices in the graph
        n = len(graph)

        # Stores the state of each node
        # 0 = Unvisited, 1 = Visiting, 2 = Safe
        state = [0] * n

        # DFS function to check whether a node is safe
        def dfs(node):

            # If the node is currently being visited
            # it means a cycle exists
            if state[node] == 1:
                return False

            # If the node is already marked as safe
            if state[node] == 2:
                return True

            # Mark the current node as visiting
            state[node] = 1

            # Explore all neighboring nodes
            for neighbor in graph[node]:

                # If any neighbor is part of a cycle
                if not dfs(neighbor):
                    return False

            # Mark the current node as safe
            state[node] = 2

            # Return True because the node is safe
            return True

        # Stores all eventual safe nodes
        result = []

        # Traverse every node in the graph
        for node in range(n):

            # Check whether the current node is safe
            if dfs(node):

                # Add the safe node to the result
                result.append(node)

        # Return all safe nodes in sorted order
        return result

# The core concept is to find all nodes that eventually lead to terminal nodes without entering a cycle. Use DFS with three states: 0 (Unvisited), 1 (Visiting), and 2 (Safe). When DFS visits a node, mark it as Visiting and explore all its neighbors. If DFS encounters a node that is already Visiting, a cycle exists, so the current node is unsafe. If all neighboring nodes are safe, mark the current node as Safe. Finally, traverse all nodes and collect those marked as safe. Since nodes are processed in their original order, the result is automatically sorted.